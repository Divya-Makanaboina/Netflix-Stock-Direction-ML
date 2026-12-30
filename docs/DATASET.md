# Dataset and provenance

## Source

- Provider: Databento Historical API
- Feed: XNAS.ITCH
- Schema: ohlcv-1d
- Instrument: NFLX
- Original request: start=2020-01-01; end=2024-12-31
- Recorded first and last timestamp: 2020-01-02 and 2024-12-30, UTC
- Raw response: 1,257 rows and nine data columns plus datetime index; ten columns after resetting the index.

The records represent daily trading bars from the selected feed, not necessarily split-adjusted consolidated market prices. Verify coverage, corporate actions, exchange-session conventions and entitlement terms before additional experiments.

## Source fields

| Field | Meaning |
|---|---|
| Date / ts_event | UTC timestamp identifying the daily bar |
| Open | Opening trade price in the bar |
| High | Highest observed price |
| Low | Lowest observed price |
| Price / close | Closing price |
| Volume | Reported traded volume |
| symbol | Ticker |
| rtype | Databento record-type identifier |
| publisher_id | Data publisher identifier |
| instrument_id | Provider-specific instrument identifier |

## Original processing

The notebook reported zero raw missing values and zero duplicate rows. IQR outlier checks retained observations judged to reflect market fluctuations; this is not independent proof of data accuracy. A five-day moving-average feature was added before the 18 further engineered features. Rolling-window warm-up rows were dropped.

| Group | Engineered columns |
|---|---|
| Price/return | Daily_Return, Price_Difference, High_Low_Spread, Open_Close_Difference, Price_MA_Ratio |
| Trend | MA_5, MA_20, EMA_12, EMA_26 |
| Volatility | Volatility_5, Volatility_20, BB_Upper, BB_Lower |
| Momentum | MACD, MACD_Signal, RSI, Momentum_10 |
| Trading activity | Volume_Change |

The additional Price_Smoothed column was created before this 18-feature stage. Price_Category was subsequently formed using three quantile bins and encoded as numbers. It is not the direction-prediction target.

After engineering: 29 columns; after binning: 30 columns and 1,238 observations (as evidenced by original bin counts and second notebook input). Correlation filtering removed 12 columns, creating an 18-column export called Netflix_Project2_Data.csv. The original modeling notebook instead loaded Project2_Input.csv, which retained 30 columns including Price. It formed 1,237 labeled observations with 27 predictors after removing the date, symbol, next-day price, target and price-category fields.

## Publication restrictions

No raw or processed Databento data, row excerpts, data-derived plots or API credentials are included in this package. Obtain data through your authorized account and review the applicable data redistribution and derived-data terms before publishing any data or saved notebook output. The actual training input is not included and was not independently verified.
