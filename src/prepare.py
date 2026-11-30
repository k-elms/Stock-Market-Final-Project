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

def stock_features(df):
    tables = []
    for ticker in df["ticker"].unique():
        stock = df[df["ticker"] == ticker].copy()
        stock["five_day"] = stock["today_ret"].rolling(5).mean()
        stock["twenty_day"] = stock["today_ret"].rolling(20).mean()
        stock["ten_day_sd"] = stock["today_ret"].rolling(10).std()
        stock["twen_day_sd"] = stock["today_ret"].rolling(20).std()
        stock["vol"] = stock["Volume"].shift(1)
        stock["vol_change"] = np.log(stock["Volume"]/ stock["vol"])
        tables.append(stock)
    combined = pd.concat(tables)
    combined["rank"] = combined.groupby("Date")["today_ret"].rank(pct=True)
    return combined

def load_fred(series_ids, folder):
    load = []
    for series in series_ids:
        file_path = f"{folder}/{series}.csv"
        df = pd.read_csv(file_path)
        df["value"] = pd.to_numeric(df["value"], errors="coerce")
        df["date"] = pd.to_datetime(df["date"])
        df = df.rename(columns = {"value": series})
        df = df.set_index("date")
        load.append(df)
    combine = pd.concat(load, axis = 1)
    combine = combine.ffill()
    return combine

def macro(features, fred):
    for series in fred.columns:
        for lag in range(1, 6):
            new_col = f"{series}_lag{lag}"
            fred[new_col] = fred[series].shift(lag)
    fred = fred.drop(columns = ["DFF", "T10Y2Y", "VIXCLS"])
    fred = fred.reset_index()
    merged = pd.merge(features, fred, left_on = "Date", right_on = "date", how = "left")
    merged = merged.drop(columns = ["date"])
    return merged

def build():
    tickers = load_tickers("configs/dow30.txt")
    prices = load_prices(tickers, "data/raw/prices")
    label = make_label(prices)
    features = stock_features(label)
    loaded = load_fred(["DFF", "T10Y2Y", "VIXCLS"], "data/raw/fred")
    test_macro = macro(features, loaded)
    final = test_macro.dropna()
    return final
    
if __name__ == "__main__":
    final = build()
    print(final.shape)
    final.to_csv("data/cleaned/final.csv", index = False)
    #print("Close <= 0:", (final["Close"] <= 0).sum()) # sanity checks for me
    #print("Volume <= 0:", (final["Volume"] <= 0).sum()) # another sanity check
    #print("inf in vol_change:", np.isinf(final["vol_change"]).sum()) # sanity check pt 3