import pandas as pd
from prepare import build
from sklearn.pipeline import make_pipeline
from sklearn.preprocessing import StandardScaler
from sklearn.linear_model import LogisticRegression
from sklearn.ensemble import RandomForestClassifier
from sklearn.metrics import (accuracy_score, precision_score, recall_score, roc_curve, roc_auc_score)
from sklearn.model_selection import train_test_split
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
        x_train = train[FEATURES]
        y_train = train["y"]
        x_test = test[FEATURES]
        y_test = test["y"]
        logreg = make_pipeline(StandardScaler(), LogisticRegression(max_iter=1000))
        logreg.fit(x_train, y_train)
        y_predict_log = logreg.predict(x_test)
        y_score_log = logreg.predict_proba(x_test)[:, 1]
        rf = RandomForestClassifier(n_estimators = 100, max_depth = 6, random_state = 42)
        rf.fit(x_train, y_train)
        y_predict_rf = rf.predict(x_test)
        y_score_rf = rf.predict_proba(x_test)[:, 1]
        model_dict = {"year": year, "model": "logistic", "accuracy": accuracy_score(y_test, y_predict_log), 
                      "precision": precision_score(y_test, y_predict_log), "recall": recall_score(y_test, y_predict_log), 
                      "roc_auc": roc_auc_score(y_test, y_score_log)}
        results.append(model_dict)
        forest_dict = {"year": year, "model": "random_forest", "accuracy": accuracy_score(y_test, y_predict_rf), 
                      "precision": precision_score(y_test, y_predict_rf), "recall": recall_score(y_test, y_predict_rf), 
                      "roc_auc": roc_auc_score(y_test, y_score_rf)}
        results.append(forest_dict)
    return pd.DataFrame(results)

if __name__ == "__main__":
    final = build()
    walk_forward(final)
    res = walk_forward(final)
    print(res)