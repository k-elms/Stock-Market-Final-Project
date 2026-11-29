import pandas as pd
import numpy as np
from download import load_tickers

def load_prices(tickers, folder):
    all_dfs = []
    for ticker in tickers:
        file_path = f"{folder}/{ticker}.csv"
        df = pd.read_csv(file_path)
        df = df[["Date", "Close", "Volume"]]
        df["Date"] = pd.to_datetime(df["Date"].str[:10])
        df["ticker"] = ticker
        all_dfs.append(df)
    combined = pd.concat(all_dfs)
    return combined

def make_label(df):
    df = df.sort_values(["ticker", "Date"])
    df["previous"] = df.groupby("ticker")["Close"].shift(1)
    df["today_ret"] = np.log(df["Close"] / df["previous"])
    df["next_ret"] = df.groupby("ticker")["today_ret"].shift(-1)
    df = df.dropna(subset = ["next_ret"])
    df["y"] = (df["next_ret"] > 0).astype(int)
    return df

tickers = load_tickers("configs/dow30.txt")
prices = load_prices(tickers, "data/raw/prices")
print(prices.head())
print(prices.shape)

label = make_label(prices)
print(label.head())
print(label.shape)
print(label["y"].mean())
