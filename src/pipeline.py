"""Publication reference adaptation of a graduate team project, not original coursework."""
from __future__ import annotations

import argparse
import json
import os
from pathlib import Path

import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
import numpy as np
import pandas as pd
from sklearn.base import BaseEstimator, TransformerMixin
from sklearn.dummy import DummyClassifier
from sklearn.linear_model import LogisticRegression
from sklearn.metrics import (
    accuracy_score, precision_score, recall_score, f1_score, roc_auc_score,
    ConfusionMatrixDisplay, RocCurveDisplay,
)
from sklearn.model_selection import GridSearchCV, TimeSeriesSplit
from sklearn.neighbors import KNeighborsClassifier
from sklearn.pipeline import Pipeline
from sklearn.preprocessing import StandardScaler
from sklearn.svm import SVC


class CorrelationFilter(TransformerMixin, BaseEstimator):
    """Fit an upper-triangle absolute Pearson correlation filter on training data."""
    def __init__(self, threshold=0.95):
        self.threshold = threshold

    def fit(self, X, y=None):
        X = np.asarray(X, dtype=float)
        with np.errstate(invalid="ignore", divide="ignore"):
            corr = np.abs(np.corrcoef(X, rowvar=False))
        corr = np.atleast_2d(corr)
        upper = np.triu(corr, k=1)
        self.keep_ = ~np.any(upper > self.threshold, axis=0)
        return self

    def transform(self, X):
        return np.asarray(X, dtype=float)[:, self.keep_]


def load_bars(csv: Path | None, fetch: bool) -> pd.DataFrame:
    if fetch:
        key = os.environ.get("DATABENTO_API_KEY")
        if not key:
            raise RuntimeError("Set DATABENTO_API_KEY privately before using --fetch.")
        import databento as db
        data = db.Historical(key).timeseries.get_range(
            dataset="XNAS.ITCH", schema="ohlcv-1d", symbols="NFLX",
            start="2020-01-01", end="2024-12-31",
        ).to_df().reset_index()
    else:
        data = pd.read_csv(csv)
    data = data.rename(columns=lambda x: str(x).strip().lower())
    data = data.rename(columns={"ts_event": "date", "price": "close"})
    required = ["date", "open", "high", "low", "close", "volume"]
    if not set(required).issubset(data.columns):
        raise ValueError(f"Required fields: {required}; got {list(data.columns)}")
    data = data[required].copy()
    data["date"] = pd.to_datetime(data["date"], utc=True, errors="raise")
    for name in required[1:]:
        data[name] = pd.to_numeric(data[name], errors="raise")
    data = data.drop_duplicates().sort_values("date").reset_index(drop=True)
    if data["date"].duplicated().any():
        raise ValueError("Conflicting daily bars: resolve duplicate dates first.")
    if data.isna().any().any() or not np.isfinite(data[required[1:]].to_numpy()).all():
        raise ValueError("Missing or non-finite raw fields. Resolve before training.")
    invalid = (
        (data["high"] < data[["open", "close", "low"]].max(axis=1))
        | (data["low"] > data[["open", "close", "high"]].min(axis=1))
        | (data[["open", "high", "low", "close"]] <= 0).any(axis=1)
        | (data["volume"] < 0)
    )
    if invalid.any():
        raise ValueError("Invalid OHLCV bars; check data provider and units.")
    return data


def make_features(bars: pd.DataFrame) -> tuple[pd.DataFrame, list[str]]:
    df = bars.copy()
    close = df["close"]
    df["Daily_Return"] = close.pct_change()
    df["Price_Difference"] = close.diff()
    df["High_Low_Spread"] = df["high"] - df["low"]
    df["Open_Close_Difference"] = close - df["open"]
    for window in (5, 20):
        df[f"MA_{window}"] = close.rolling(window).mean()
        df[f"Volatility_{window}"] = close.rolling(window).std()
    df["EMA_12"] = close.ewm(span=12).mean()
    df["EMA_26"] = close.ewm(span=26).mean()
    df["MACD"] = df["EMA_12"] - df["EMA_26"]
    df["MACD_Signal"] = df["MACD"].ewm(span=9).mean()
    df["BB_Upper"] = df["MA_20"] + 2 * df["Volatility_20"]
    df["BB_Lower"] = df["MA_20"] - 2 * df["Volatility_20"]
    delta = close.diff()
    gain = delta.clip(lower=0).fillna(0).rolling(14).mean()
    loss = (-delta.clip(upper=0)).fillna(0).rolling(14).mean()
    rsi = 100 - 100 / (1 + gain / loss)
    df["RSI"] = rsi.mask((gain == 0) & (loss == 0), 50)
    df["Momentum_10"] = close - close.shift(10)
    df["Volume_Change"] = df["volume"].pct_change()
    df["Price_MA_Ratio"] = close / df["MA_20"]
    df["next_close"] = close.shift(-1)
    df["target"] = (df["next_close"] > close).astype(int)
    feature_cols = [c for c in df if c not in ("date", "next_close", "target")]
    df = df.replace([np.inf, -np.inf], np.nan).dropna().reset_index(drop=True)
    return df, feature_cols


def metrics(model, X, y) -> dict:
    pred = model.predict(X)
    score = (model.decision_function(X) if hasattr(model, "decision_function")
             else model.predict_proba(X)[:, 1])
    return {
        "accuracy": float(accuracy_score(y, pred)),
        "precision_up": float(precision_score(y, pred, zero_division=0)),
        "recall_up": float(recall_score(y, pred, zero_division=0)),
        "f1_up": float(f1_score(y, pred, zero_division=0)),
        "roc_auc": float(roc_auc_score(y, score)) if len(np.unique(y)) == 2 else None,
    }


def main():
    p = argparse.ArgumentParser(description=__doc__)
    group = p.add_mutually_exclusive_group(required=True)
    group.add_argument("--csv", type=Path)
    group.add_argument("--fetch", action="store_true")
    p.add_argument("--output-dir", type=Path, default=Path("outputs"))
    args = p.parse_args()
    out = args.output_dir
    out.mkdir(parents=True, exist_ok=True)
    bars = load_bars(args.csv, args.fetch)
    df, features = make_features(bars)
    if len(df) < 100:
        raise ValueError("At least 100 labeled observations are required.")
    X, y = df[features], df["target"]
    n = len(df)
    a, b = int(n * 0.70), int(n * 0.85)
    # One-day target horizon: purge last training and validation examples
    # because the labels of those rows depend on the next partition.
    Xtr, ytr = X.iloc[:a-1], y.iloc[:a-1]
    Xv, yv = X.iloc[a:b-1], y.iloc[a:b-1]
    Xt, yt = X.iloc[b:], y.iloc[b:]
    if any(z.nunique() < 2 for z in (ytr, yv, yt)):
        raise ValueError("Each partition needs both classes for ROC-AUC.")
    cv = TimeSeriesSplit(n_splits=3, gap=1)
    for tr, v in cv.split(Xtr):
        if ytr.iloc[tr].nunique() < 2 or ytr.iloc[v].nunique() < 2:
            raise ValueError("Each chronological CV fold needs both classes.")
    candidates = {
        "logistic_regression": (LogisticRegression(max_iter=1000, random_state=42),
                                {"model__C": [0.1, 1, 10]}),
        "knn": (KNeighborsClassifier(), {"model__n_neighbors": [3, 5, 9],
                 "model__weights": ["uniform", "distance"], "model__metric": ["euclidean", "manhattan"]}),
        "svm": (SVC(cache_size=200, max_iter=100000),
                {"model__C": [0.1, 1, 10], "model__kernel": ["rbf"],
                 "model__gamma": ["scale", "auto"]}),
    }
    dummy = DummyClassifier(strategy="most_frequent").fit(Xtr, ytr)
    trained = {}
    validation = {"majority_baseline": metrics(dummy, Xv, yv)}
    params = {}
    for name, (estimator, grid) in candidates.items():
        pipe = Pipeline([("correlation", CorrelationFilter()),
                         ("scale", StandardScaler()), ("model", estimator)])
        search = GridSearchCV(pipe, grid, cv=cv, scoring="roc_auc", n_jobs=1, error_score="raise")
        search.fit(Xtr, ytr)
        trained[name] = search.best_estimator_
        validation[name] = metrics(trained[name], Xv, yv)
        params[name] = {"best_parameters": search.best_params_,
                        "best_cv_roc_auc": float(search.best_score_)}
    ranking = sorted(trained, key=lambda k: (
        validation[k]["roc_auc"], validation[k]["f1_up"], validation[k]["accuracy"]), reverse=True)
    selected = ranking[0]
    test = {"majority_baseline": metrics(dummy, Xt, yt),
            selected: metrics(trained[selected], Xt, yt)}
    report = {
        "raw_rows": int(len(bars)), "labeled_rows": int(n),
        "predictor_count_before_fold_filter": len(features),
        "split_sizes": {"train": len(Xtr), "validation": len(Xv), "test": len(Xt), "purged": 2},
        "hyperparameter_search": params, "validation": validation,
        "validation_selected_model": selected, "test": test,
    }
    (out / "metrics.json").write_text(json.dumps(report, indent=2) + "\n")
    df.to_csv(out / "engineered_local_data.csv", index=False)
    fig, ax = plt.subplots(figsize=(7, 5))
    for name, model in trained.items():
        RocCurveDisplay.from_estimator(model, Xv, yv, ax=ax, name=name)
    ax.plot([0, 1], [0, 1], "--", color="gray")
    fig.tight_layout()
    fig.savefig(out / "validation_roc.png", dpi=150)
    plt.close(fig)
    fig, ax = plt.subplots(figsize=(5, 4))
    ConfusionMatrixDisplay.from_estimator(trained[selected], Xt, yt, ax=ax, display_labels=["Down/flat", "Up"])
    ax.set_title(f"Test: {selected}")
    fig.tight_layout()
    fig.savefig(out / "test_confusion.png", dpi=150)
    plt.close(fig)
    print(json.dumps(report, indent=2))


if __name__ == "__main__":
    main()
