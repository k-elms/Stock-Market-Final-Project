import pandas as pd
from prepare import build
from sklearn.pipeline import make_pipeline
from sklearn.preprocessing import StandardScaler
from sklearn.linear_model import LogisticRegression
from sklearn.ensemble import RandomForestClassifier
from sklearn.metrics import (accuracy_score, precision_score, recall_score, roc_curve, roc_auc_score)
import matplotlib.pyplot as plt

FEATURES = ["today_ret", "five_day", "twenty_day", "ten_day_sd", "twen_day_sd",
            "vol_change", "rank", "DFF_lag1", "DFF_lag2", "DFF_lag3", "DFF_lag4",
            "DFF_lag5", "T10Y2Y_lag1", "T10Y2Y_lag2", "T10Y2Y_lag3", "T10Y2Y_lag4",
            "T10Y2Y_lag5", "VIXCLS_lag1", "VIXCLS_lag2", "VIXCLS_lag3", "VIXCLS_lag4",
            "VIXCLS_lag5"]

def walk_forward(final):
    results = []
    for year in range(2019, 2027):
        train = final[final["Date"] < f"{year}-01-01"]
        test = final[(final["Date"] >= f"{year}-01-01") & (final["Date"] < f"{year + 1}-01-01")]
        print(year)
        print(len(train))
        print(len(test))

if __name__ == "__main__":
    final = build()
    walk_forward(final)