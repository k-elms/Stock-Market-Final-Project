import yfinance as yf
import pandas as pd

def load_tickers(path):
    tickers = []
    with open(path) as f:
        for line in f:
            stripped = line.strip()
            if stripped:
                tickers.append(stripped)
        return tickers
#tickers = load_tickers("configs/dow30.txt") (test line)
#print(len(tickers), tickers[:3]) (test line)

aapl = yf.Ticker("AAPL")
df = aapl.history(start = "2015-01-01", end = "2026-11-01")
#print(df.head())
#print(df.shape)

def download_prices(tickers, start, end, folder):
    for ticker in tickers:
        file_path = f"{folder}/{ticker}.csv"
        try:
            pd.read_csv(file_path)
        except FileNotFoundError:
            stock = yf.Ticker(ticker)
            df = stock.history(start = start, end = end)
            df.to_csv(file_path)
tickers = load_tickers("configs/dow30.txt")
download_prices(tickers, "2015-01-01", "2026-11-01", "data/raw/prices")