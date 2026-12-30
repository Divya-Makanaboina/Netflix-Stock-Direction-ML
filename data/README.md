# Local data (not tracked)

Use your authorized historical daily OHLCV CSV; no dataset is redistributed here.

Required columns (case-insensitive): Date (or ts_event), Open, High, Low, Price (or Close), and Volume. Additional source columns are permitted and ignored by the reference classifier. Each record represents a daily bar; sort by timestamp.

The original raw export was named NFLX_Databento.csv. The original final selected export (Netflix_Project2_Data.csv) is not suitable for this reference pipeline because its raw closing price was removed. The original modeling file Project2_Input.csv appears to be a separately prepared 30-column transformed file; use raw OHLCV instead for the revised workflow.

Check your provider's license and costs before acquiring or sharing data.
