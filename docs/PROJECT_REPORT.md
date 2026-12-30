# Technical project report

## Problem and motivation

The project explores an applied binary classification question: can historical daily NFLX market observations inform the direction of the next trading day's close? It demonstrates a complete learning workflow for transforming a financial time series into a supervised-learning problem, comparing algorithms and interpreting generalization challenges.

## Architecture

```mermaid
flowchart TD
  A[Databento daily OHLCV bars] --> B[Quality assessment and cleaning]
  B --> C[Exploratory plots and statistics]
  C --> D[Historical technical indicators]
  D --> E[Next-day direction label from raw close]
  E --> F[Chronological data split]
  F --> G[Train-only preprocessing and model tuning]
  G --> H[Compare validation metrics and baseline]
  H --> I[Final test of selected model]
```

The diagram is the recommended publication architecture. The course notebooks demonstrated full-dataset transformations before modeling; see the limitations for that distinction.

## Data acquisition and inspection

The first notebook queried XNAS.ITCH daily OHLCV data with the Databento API for NFLX and sorted observations by date. It examined completeness, types and distributions, duplicate records, IQR outliers, noise, integrity and correlations. EDA included histograms, boxplots, price/volume plots, a correlation heatmap, pairwise plots and rolling-average trends. The analysis observed strong intercorrelation of OHLC price fields, while trading volume was more dispersed.

## Feature design

Feature families capture price changes, daily range, volume changes, trend, short-term volatility and momentum. Technical indicators were computed with pandas operations, including moving averages, MACD, RSI, Bollinger Bands, and 5/20-day rolling statistics. The notebook also demonstrated standardization, encoding, quantile binning, and high-correlation feature removal. See DATASET.md for the field-level details.

## Classification and evaluation

The next-day comparison defines Up as 1 and Down/unchanged as 0. Logistic Regression provides an interpretable linear comparison; KNN evaluates neighborhood-based patterns; SVM was attempted to explore potentially nonlinear boundaries. The original notebooks used a 70/15/15 chronological holdout and GridSearchCV. Recorded Logistic Regression and KNN validation results were below a majority-class accuracy benchmark; SVM tuning was incomplete.

Metrics: accuracy is the share of correct labels; precision is the proportion of predicted Up labels that are Up; recall is the share of actual Up labels found; F1 balances precision and recall; ROC-AUC measures ranking across thresholds. Confusion matrices show class-specific errors. The planned final evaluation had no saved outputs, so no final performance is claimed.

## Reproducibility and security

- Keep API credentials out of code, metadata, logs, notebooks and Git history.
- Obtain data locally with the same query settings or use an authorized CSV.
- Retain unscaled closing prices for target creation and avoid using future or derived-target fields in the predictor matrix.
- Fit transformations and parameter tuning only within training folds, and keep the final holdout untouched during model selection.
- Validate notebook execution from a fresh runtime and record the exact environment and input provenance.

## Evidence of learning

Python and pandas data wrangling; API integration; descriptive statistics and data-quality checks; financial time-series feature engineering; scikit-learn preprocessing and classification; hyperparameter search; model metrics and visualization; data leakage awareness; reproducibility and secure credential handling.

## Future work

Re-run all models from a fresh, consistent dataset using forward-only cross-validation; document saved ROC-AUC and final test metrics; compare against baselines over multiple time windows; review corporate-action treatment and data quality; consider adding external features and comparing their incremental predictive value without using future information. Any trading performance study would additionally require a separate realistic cost-aware backtest.
