# Netflix stock direction classification

Graduate BUAN 6341 Data Mining team project, University of Texas at Dallas (MS Information Technology Management). This repository is a **portfolio revision** of the original coursework, including AI-assisted code/documentation cleanup. It demonstrates market-data preparation, feature engineering, supervised classification and time-series evaluation, not a trading system.

## Project at a glance

- **Data:** Databento Nasdaq TotalView-ITCH (XNAS.ITCH), NFLX, UTC-calendar OHLCV daily bars. Requested 2020-01-01 (inclusive) through 2024-12-31 (exclusive).
- **Recorded revised run:** 1,343 raw bars; 1,324 usable feature rows with 29 columns; 24 numeric modeling predictors; 1,323 labels. The retained dates spanned 2020-01-24 through 2024-12-30 UTC, including 75 Saturday-dated bars.
- **Target:** After the current UTC bar completes, predict whether the next available retained bar closes higher (1) or does not increase (0). Not the next official exchange session.
- **Features:** 18 derived variables (returns, differences, spreads, moving averages, price-level volatility, MACD, Bollinger Bands, RSI, momentum, volume change and price/MA ratio), plus trailing Price_Smoothed and five OHLCV measures.
- **Evaluation:** Chronological roughly 70/15/15 split with one observation purged at each boundary; 925 train, 197 validation, 199 test. Five-fold expanding time-series CV (gap=1), fold-local StandardScaler, GridSearchCV, majority-class baseline.
- **Models:** Logistic Regression, KNN, SVM. Select by validation accuracy; final evaluation only for selected model and baseline, without refitting on validation or tuning on test.

## Workflow

1. [Data preparation and feature engineering](notebooks/01_data_preparation.ipynb) — retrieve the data, check quality, explore distributions, calculate trailing features and export private unscaled data.
2. [Machine learning classification](notebooks/02_classification.ipynb) — construct the target, split chronologically, fit pipelines, evaluate with a baseline and ROC/confusion matrices.
3. Read [recorded results](docs/RESULTS.md) and [data/methodology notes](docs/DATASET.md).

The original full-sample scaling, binning and correlation-filtering exercise is retained as a clearly labeled teaching appendix in Notebook 1; it is **not** used for the revised classification. It reduced 30 columns to 18 in the recorded run. Model fitting instead uses the unscaled 29-column export and excludes identifiers, dates, and future labels.

## Recorded results

| Validation model | Accuracy | Balanced accuracy | ROC-AUC | Positive-class F1 |
|---|---:|---:|---:|---:|
| Majority baseline | 51.78% | 50.00% | 0.5000 | 0.6823 |
| Logistic Regression | 52.28% | 51.43% | 0.4924 | 0.6210 |
| KNN | 53.30% | 53.64% | 0.5463 | 0.4945 |
| SVM | 51.78% | 52.06% | 0.5193 | 0.4865 |

| Held-out test | Accuracy | Balanced accuracy | ROC-AUC | Positive-class F1 |
|---|---:|---:|---:|---:|
| Majority baseline | 56.28% | 50.00% | 0.5000 | 0.7203 |
| KNN (validation-selected) | 47.74% | 49.59% | 0.5069 | 0.4286 |

KNN led validation accuracy; it **did not beat the baseline on the held-out test set**. The results do not establish a reliably predictive model. Metrics are from the recorded Colab rerun of the uploaded notebooks, not from a new historical data request. See [RESULTS](docs/RESULTS.md) for the complete metrics.

### Recorded evaluation figures

![Validation ROC comparison](figures/validation_roc.png)

![Final held-out KNN confusion matrix](figures/test_confusion_matrix.png)

Additional [validation metric chart](figures/validation_comparison.png). Figures are aggregate evaluation outputs extracted from the recorded Colab run, not raw market data.

## Reproduce locally or in Colab

- Use Python 3.13 or a compatible Python environment. In a local virtual environment, install with `pip install -r requirements.txt`, then run Jupyter (install Jupyter separately if needed).
- In Colab, install the listed dependencies if missing; set `DATABENTO_API_KEY` in Secrets with notebook access, **never in a code cell**. For local use you can set the environment variable before launching Jupyter or enter the key in the notebook's hidden prompt.
- Review provider access and potential charges before running Notebook 1's data request. Run the cells in order. It produces `Project2_Input.csv` in the current working directory. This is private, locally generated data.
- Run Notebook 2 from the same working directory, or upload the private CSV into its separate Colab session. It regenerates evaluation tables and plots.
- Notebook outputs are intentionally cleared to prevent publishing market data, credentials, and stale outputs. A synthetic offline smoke test checked the core calculations and modeling path; no independent Databento historical download was made. Provider revisions and library versions may change results.

## Repository contents

```
notebooks/
  01_data_preparation.ipynb
  02_classification.ipynb
docs/
  DATASET.md
  RESULTS.md
  CONTRIBUTIONS.md
data/
  README.md
figures/
  validation_roc.png
  validation_comparison.png
  test_confusion_matrix.png
requirements.txt
.gitignore
NOTICE.md
```

## Data access, rights and attribution

Market data is not included. Each reader must obtain their own provider access and comply with applicable data entitlements and terms: [Databento OHLCV documentation](https://databento.com/docs/schemas/ohlcv); consult the provider and applicable exchange terms for redistribution decisions. This project contains original team coursework and later portfolio improvements; public publication is contingent on course and teammate permissions. No open-source license is granted by this package. See [NOTICE](NOTICE.md) and [CONTRIBUTIONS](docs/CONTRIBUTIONS.md).
