# Recorded results and methodological review

## Evidence from the original notebooks

Project 1 recorded 1,257 initial OHLCV observations, 0 missing values, 0 duplicate rows, an expansion to 29 columns after the 18 additional engineered variables, 30 columns after price binning, and 18 after correlation filtering. Twelve of thirty columns were removed (40% of columns); this is a dimensionality reduction, not a measured performance improvement.

Project 2 previewed a 1,238 × 30 input and formed a 1,237 × 27 feature matrix with a one-trading-day target. It used a chronological 70/15/15 split.

| Split | Rows | Up | Down/unchanged |
|---|---:|---:|---:|
| Training | 865 | 441 | 424 |
| Validation | 185 | 96 | 89 |
| Test | 187 | 104 | 83 |
| Total | 1,237 | 641 | 596 |

### Saved validation outputs

| Classifier | Accuracy | Precision (Up) | Recall (Up) | F1 (Up) | Best CV accuracy |
|---|---:|---:|---:|---:|---:|
| Logistic Regression | 0.4757 | 0.4915 | 0.3021 | 0.3742 | 0.5075 |
| k-Nearest Neighbors | 0.4324 | 0.4536 | 0.4583 | 0.4560 | 0.5341 |
| SVM | — | — | — | — | — |

Logistic Regression best recorded settings: C=1, max_iter=500, solver=lbfgs. KNN: Manhattan distance, k=9, uniform weights. Saved SVM runs show a KeyboardInterrupt and a NameError for X_train. No final SVM metric, model ranking, ROC-AUC or test performance was available. The validation split's majority-class benchmark is 96/185 = 51.89% accuracy; neither recorded model reached it. This is useful evidence of the difficulty of the task, not proof of successful prediction.

Model selection and unseen-test evaluation were implemented as code in the original notebook, but saved output is absent. Avoid claiming a winning model, final test score, profitable strategy or production readiness.

## Limitations discovered during publication review

1. The first notebook's selected CSV dropped Price and other predictors, while the second notebook loaded a 30-column input with Price. Preserve raw close values for creating labels and verify exact input lineage.
2. The original scaling, binning and correlation analysis in Project 1 were fitted across the whole historical dataset; if that data is used for modeling, this may leak future distribution information.
3. GridSearchCV used integer cv values (five folds for Logistic Regression and KNN; three for SVM). These are not explicit forward-only time-series folds. A chronological outer split alone does not eliminate tuning leakage.
4. Volume and provider identifiers were excluded from some scaling choices due to their unsigned dtypes; unscaled magnitudes can cause poor behavior in distance-based methods and SVM. Provider identifiers may encode artifacts rather than economically meaningful predictors.
5. Historical sample contains a single ticker and one historical window. Corporate actions, costs, slippage and statistical significance were not assessed.
6. Some conclusions in the original narrative report inconsistent feature totals. This documentation uses actual code outputs.

## Reference workflow (new portfolio adaptation)

The included script uses raw close prices to construct the future-derived label, derives predictors only from present and past observations, drops metadata identifiers, fits scaling and correlation filtering inside each training fold, uses a one-day purge at split boundaries and TimeSeriesSplit(gap=1), and runs a limited SVM grid alongside the other two models. It compares against a majority-class baseline and reports validation metrics for all candidates followed by test metrics only for the validation-selected candidate and baseline.

These changes are recommendations and newly prepared reference code, not claims about the original student implementation. A synthetic-data smoke test is not a market-performance evaluation. Run the revised pipeline using authorized historical data to obtain new, defensible metrics; report those separately and do not overwrite the classroom results above.
