# Dataset and methodology

Source: Databento XNAS.ITCH, schema ohlcv-1d, symbol NFLX; request start 2020-01-01 inclusive and end 2024-12-31 exclusive (UTC). Databento aligns this schema to UTC calendar dates. See https://databento.com/docs/schemas/ohlcv. The 75 Saturday dates in the retained data are consistent with UTC boundaries and possible Friday after-hours trading; specific individual trades were not investigated. Do not treat the bars as official exchange-session closes.

## Data ownership
Raw and derived market-data rows are not included; obtain your own permitted account/data. The generated CSV is private. Do not redistribute it or outputs containing market values without the appropriate permissions. Check provider terms before publishing aggregate analysis.

## Feature schema
| Category | Fields |
|---|---|
| Timestamp/metadata, excluded | Date, rtype, publisher_id, instrument_id, symbol |
| Raw/bar measurements | Open, High, Low, Price, Volume |
| Trailing smoothing | Price_Smoothed |
| Engineered (18) | Daily_Return, Price_Difference, High_Low_Spread, Open_Close_Difference, MA_5, MA_20, Volatility_5, Volatility_20, EMA_12, EMA_26, MACD, MACD_Signal, BB_Upper, BB_Lower, RSI, Momentum_10, Volume_Change, Price_MA_Ratio |

All windows count observed bars, not elapsed calendar days. Price_Smoothed is trailing 5-bar mean; EMA uses pandas default adjusted weighted mean; RSI uses 14-bar simple rolling gains/losses; Volatility_5/20 are price-level rolling standard deviations; Bollinger Bands use MA_20 ± 2 rolling standard deviations. Predictors are observable only at completed-bar time. Corporate-action adjustments are not validated.

## Validation
The modeling export remains unscaled. The future price is used exclusively to create the label, then dropped alongside metadata. The two chronological split boundaries omit the last previous observation to avoid target overlap. TimeSeriesSplit(gap=1, n_splits=5) and fold-specific standardization prevent the particular preprocessing/boundary leakage identified in the old coursework experiment. These safeguards do not prove absence of all research-design bias: full-sample EDA predates the revised experiment; a fresh holdout and pre-specified hypothesis/feature set would strengthen it.

## Reproducibility
Recorded Colab logs report Python 3.13.9, databento 0.94.0, pandas 3.1.2, numpy 2.2.6, matplotlib 3.10.0, seaborn 0.13.2. The exact scikit-learn version was not recorded; dependency ranges reflect this. New runs may differ. The original recorded coursework had a different number of rows; revised results are not a like-for-like historical performance comparison.

## Publication-copy checks
The core preparation/export and entire classifier were executed against 460 randomly generated synthetic bars in an offline Python 3.12.16 environment (pandas 2.2.3, NumPy 2.3.5, scikit-learn 1.8.0). Credential/API calls and exploratory rendering were skipped; classifier grid searches ran serially for the smoke test. The 29-column export, 24 predictors, chronological partition, validation comparison and final test report executed successfully. This confirms code execution on synthetic input, not reproduction of historical metrics.
