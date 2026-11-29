import requests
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

def download_prices(tickers, start, end, folder):
    for ticker in tickers:
        file_path = f"{folder}/{ticker}.csv"
        try:
            pd.read_csv(file_path)
        except FileNotFoundError:
            stock = yf.Ticker(ticker)
            df = stock.history(start = start, end = end)
            df.to_csv(file_path)

def load_api_key(path):
    with open(path) as f:
        for line in f:
            cleaned = line.strip()
            if cleaned:
                parts = cleaned.split("=")
        return parts[1]

def download_fred(series_ids, api_key, start, end, folder):
    url = "https://api.stlouisfed.org/fred/series/observations"
    for series in series_ids:
        file_path = f"{folder}/{series}.csv"
        try:
            pd.read_csv(file_path)
        except FileNotFoundError:
            result = requests.get(url, params = {"series_id": series, "api_key": api_key, "file_type": "json", "observation_start": start, "observation_end": end}, timeout=30)
            df = pd.DataFrame(result.json()["observations"])
            df = df[["date", "value"]]
            df.to_csv(file_path, index = False)

if __name__ == "__main__":
    tickers = load_tickers("configs/dow30.txt")
    api_key = load_api_key(".env")
    download_prices(tickers, "2015-01-01", "2026-11-01", "data/raw/prices")
    download_fred(series_ids=["DFF", "T10Y2Y", "VIXCLS"], api_key=api_key, start="2015-01-01", end="2026-11-01", folder="data/raw/fred")