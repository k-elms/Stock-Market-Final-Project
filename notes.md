DATA NOTES

Stocks
- Dow 30 list from project instructions: 31 tickers (list includes DOW,
  no longer in the index). Used as given. Stored in configs/dow30.txt.
- DOW data only starts 2019 (spun off from DowDuPont), so fewer rows.

Dates
- 2015-01-01 to 2026-11-01, fixed (not "today") so reruns give same data.

Prices
- yfinance, daily. Keeping Date, Close, Volume.
- Close is adjusted for splits/dividends (yfinance default).

Macro (FRED API)
- DFF: fed funds rate (short-term interest rates)
- T10Y2Y: 10yr minus 2yr Treasury yield (economic outlook / recession signal)
- VIXCLS: VIX (market fear/volatility)
- Chose daily series: monthly ones (CPI, unemployment) are released weeks
  later, so lining them up risks leakage.
- FRED marks missing days (holidays) as "." -> handle in cleaning.

Caching
- Each ticker/series saved to data/raw/prices or data/raw/fred as CSV.
- Code tries to read the CSV first; if FileNotFoundError, downloads it.
  Reruns don't re-download.

Security
- FRED API key stored in .env (gitignored), read by load_api_key().