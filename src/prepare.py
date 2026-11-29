import pandas as pd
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