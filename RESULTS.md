# Recorded Colab results

These are aggregate model metrics from the uploaded revised notebooks (December 2026), independently checked against the saved outputs and confusion matrix totals. The revised publication notebooks clear all outputs. They have not been rerun against a newly downloaded historical Databento dataset.

## Data and split
| Stage | Rows | Columns / predictors |
|---|---:|---:|
| Raw (timestamp as index) | 1,343 | 9 |
| Raw (timestamp reset) | 1,343 | 10 |
| After trailing features and warm-up | 1,324 | 29 |
| Labeled | 1,323 | 24 predictors |
| Training | 925 | 24 |
| Validation | 197 | 24 |
| Test | 199 | 24 |

Two boundary observations are purged. The recorded labeled classes were 684 Up and 639 No Increase. The training class counts were 469/456, validation 102/95, and test 112/87 (Up/No Increase).

## Validation
| Model | Best 5-fold time-series CV accuracy | Accuracy | Balanced accuracy | Precision | Recall | F1 | ROC-AUC |
|---|---:|---:|---:|---:|---:|---:|---:|
| Majority | — | 0.5178 | 0.5000 | 0.5178 | 1.0000 | 0.6823 | 0.5000 |
| Logistic Regression | 0.5013 | 0.5228 | 0.5143 | 0.5274 | 0.7549 | 0.6210 | 0.4924 |
| KNN | 0.5403 | 0.5330 | 0.5364 | 0.5625 | 0.4412 | 0.4945 | 0.5463 |
| SVM | 0.5104 | 0.5178 | 0.5206 | 0.5422 | 0.4412 | 0.4865 | 0.5193 |

Best settings: LR C=0.01; KNN n_neighbors=7, Manhattan, uniform; SVM RBF, C=10, gamma=scale. Positive class is Up. Validation accuracy selected KNN, not validation F1 or test metrics.

| Validation model | TN | FP | FN | TP |
|---|---:|---:|---:|---:|
| Majority | 0 | 95 | 0 | 102 |
| Logistic Regression | 26 | 69 | 25 | 77 |
| KNN | 60 | 35 | 57 | 45 |
| SVM | 57 | 38 | 57 | 45 |

## Held-out test
| Model | Accuracy | Balanced accuracy | Precision | Recall | F1 | ROC-AUC |
|---|---:|---:|---:|---:|---:|---:|
| Majority | 0.5628 | 0.5000 | 0.5628 | 1.0000 | 0.7203 | 0.5000 |
| KNN | 0.4774 | 0.4959 | 0.5571 | 0.3482 | 0.4286 | 0.5069 |

KNN test matrix: TN 56, FP 31, FN 73, TP 39; 95 of 199 correct. The majority classifier got 112 of 199 correct. KNN's validation accuracy advantage (three correct observations) did not generalize. The test accuracy deficit is 8.54 percentage points. The test ROC-AUC close to 0.50 indicates little evidence of ranking ability under this split. The high majority-class F1/recall reflects predicting Up for every observation. No statistical significance or strategy profitability is claimed.

## Next work
Pre-specify features, use session-aligned granular bars, assess corporate actions, and evaluate on fresh independent holdouts. No test-driven parameter changes were made in this recorded experiment.
