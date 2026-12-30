# Netflix Stock Direction — Data Mining & Machine Learning

A two-stage graduate data mining team project investigating whether historical Netflix (NFLX) daily market data can support next-trading-day price-direction classification. Prepared as part of BUAN 6341 — Data Mining, The University of Texas at Dallas.

The project demonstrates data acquisition, quality assessment, exploratory data analysis, time-series feature engineering, dimensionality reduction, supervised classification and model evaluation. It is an educational experiment, not a trading system or investment recommendation.

## At a glance

| Measure | Recorded in the course notebooks |
|---|---:|
| Market-data observations collected | 1,257 |
| Original date range observed | Jan 2, 2020 – Dec 30, 2024 |
| Additional engineered features | 18 |
| Columns after feature engineering | 29 |
| Columns after scaling and price binning | 30 |
| Columns after correlation filtering | 18 |
| Labeled observations in modeling notebook | 1,237 |
| Modeling predictors in original run | 27 |
| Chronological train / validation / test | 865 / 185 / 187 |

The 18-column export from Project 1 and the 30-column input used by Project 2 represent different dataset versions. They are not interchangeable. The table reflects the code outputs, rather than inconsistent feature counts in some of the notebook prose.

## How the work is organized

| Stage | Original course work |
|---|---|
| 1. Acquisition | Databento historical API, XNAS.ITCH, daily OHLCV bars |
| 2. Data preparation | Missing and duplicate checks, descriptive statistics, IQR outlier detection, integrity checks and visualization |
| 3. Feature engineering | Returns, price spreads, 5/20-day averages, rolling volatility, 12/26-day EMA, MACD, Bollinger Bands, RSI, momentum and volume changes |
| 4. Transformation | Demonstrated StandardScaler, categorical encoding, quantile binning and absolute-correlation filtering (>0.95) |
| 5. Classification | Predict next day's close relative to today's close: Up (1), Down/unchanged (0) |
| 6. Modeling | Logistic Regression, k-Nearest Neighbors, and attempted SVM with GridSearchCV |
| 7. Evaluation | Chronological train/validation/test design; accuracy, precision, recall, F1, confusion matrices, planned ROC-AUC and final test comparisons |

## Recorded results

These are saved **validation** outputs from the original course notebook, not results from the reference script included in this repository.

| Model | Accuracy | Precision (Up) | Recall (Up) | F1 (Up) | CV accuracy |
|---|---:|---:|---:|---:|---:|
| Logistic Regression | 47.57% | 49.15% | 30.21% | 37.42% | 50.75% |
| k-Nearest Neighbors | 43.24% | 45.36% | 45.83% | 45.60% | 53.41% |
| SVM | Not verified | Not verified | Not verified | Not verified | Not verified |

A simple always-Up prediction would achieve 51.89% validation accuracy (96/185). The two recorded classifiers did not exceed that benchmark in validation accuracy. SVM tuning was interrupted and another attempt failed because the runtime lacked training variables; downstream ROC-AUC, model ranking and test results were not saved. No best model or test performance is asserted.

See [results and limitations](docs/RESULTS.md) for interpretation and the reproducibility gaps.

## Repository structure

```text
.
├── README.md
├── requirements.txt
├── .gitignore
├── NOTICE.md
├── docs/
│   ├── DATASET.md
│   ├── PROJECT_REPORT.md
│   ├── RESULTS.md
│   └── CONTRIBUTIONS.md
├── data/
│   └── README.md
├── notebooks/
│   └── README.md
└── src/
    └── pipeline.py
```

The reference implementation is a **portfolio-preparation adaptation**, not a byte-for-byte copy of the classroom notebooks. It provides a single consistent data path, a train-only preprocessing pipeline, time-series cross-validation with a one-day gap, and a finite SVM parameter grid. Original notebook files can be added separately after sanitization and permission review. They are not included in this package.

## Reproduce the reference workflow

Use Python 3.12. From the repository root:

```bash
python -m venv .venv
source .venv/bin/activate
python -m pip install -r requirements.txt
```

### Option A — use your authorized local daily OHLCV data

Place a CSV in `data/` with a date column and opening, high, low, closing and volume fields. See [data instructions](data/README.md). Run:

```bash
python src/pipeline.py --csv data/NFLX_Databento.csv --output-dir outputs
```

### Option B — retrieve data from Databento

The provider may require a paid account, API entitlements or usage charges. Review your account terms before requesting data. Set a **new** API key in your own shell as the environment variable `DATABENTO_API_KEY`; never place it in source code or publish it in a notebook. Run:

```bash
python src/pipeline.py --fetch --output-dir outputs
```

The reference fetch uses the same request dates and schema as the original course notebook. It does not execute automatically.

The script writes an engineered local dataset, model and baseline metrics for both validation and test, best hyperparameters, and diagnostic plots. Outputs are ignored by Git. A successful synthetic-data smoke test verifies the mechanics only; the script has **not** been rerun against the licensed historical data, and results will differ from the original experiment because the validation methodology was revised.

## Responsible use

- Fit preprocessing and select hyperparameters only on training data, using ordered folds.
- Evaluate a next-day target using only features available by the previous/current market close.
- Treat price direction as a noisy binary classification problem; statistical skill is not proof of profitability.
- Do not publish provider data or notebook outputs containing licensed data without checking rights.
- This was a team academic project. Individual contributions and acknowledgments must be confirmed before publication, as described in [CONTRIBUTIONS.md](docs/CONTRIBUTIONS.md).

See [NOTICE.md](NOTICE.md) for publication permissions. No open-source license is asserted until all necessary approvals are obtained.
