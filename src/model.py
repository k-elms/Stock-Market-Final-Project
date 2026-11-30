import pandas as pd
from prepare import build
from sklearn.pipeline import make_pipeline
from sklearn.preprocessing import StandardScaler
from sklearn.linear_model import LogisticRegression
from sklearn.ensemble import RandomForestClassifier
from sklearn.metrics import (accuracy_score, precision_score, recall_score, roc_curve, roc_auc_score)
from sklearn.model_selection import train_test_split
import matplotlib.pyplot as plt
from download import load_tickers, load_api_key, download_prices, download_fred

FEATURES = ["today_ret", "five_day", "twenty_day", "ten_day_sd", "twen_day_sd",
            "vol_change", "rank", "DFF_lag1", "DFF_lag2", "DFF_lag3", "DFF_lag4",
            "DFF_lag5", "T10Y2Y_lag1", "T10Y2Y_lag2", "T10Y2Y_lag3", "T10Y2Y_lag4",
            "T10Y2Y_lag5", "VIXCLS_lag1", "VIXCLS_lag2", "VIXCLS_lag3", "VIXCLS_lag4",
            "VIXCLS_lag5"]
NO_MACRO = ["today_ret", "five_day", "twenty_day", "ten_day_sd", "twen_day_sd",
            "vol_change", "rank"]

def walk_forward(final, features):
    results = []
    for year in range(2019, 2027):
        train = final[final["Date"] < f"{year}-01-01"]
        test = final[(final["Date"] >= f"{year}-01-01") & (final["Date"] < f"{year + 1}-01-01")]
        x_train = train[features]
        y_train = train["y"]
        x_test = test[features]
        y_test = test["y"]

        logreg = make_pipeline(StandardScaler(), LogisticRegression(max_iter=1000))
        logreg.fit(x_train, y_train)
        y_predict_log = logreg.predict(x_test)
        y_score_log = logreg.predict_proba(x_test)[:, 1]

        rf = RandomForestClassifier(n_estimators = 100, max_depth = 6, random_state = 42)
        rf.fit(x_train, y_train)
        y_predict_rf = rf.predict(x_test)
        y_score_rf = rf.predict_proba(x_test)[:, 1]

        if year == 2025 and features == FEATURES:
            fpr_log, tpr_log, roc_thresh_log = roc_curve(y_test, y_score_log)
            fpr_rf, tpr_rf, roc_thresh_rf = roc_curve(y_test, y_score_rf)

            plt.plot(fpr_log, tpr_log, label = "Logistic Regression")
            plt.plot(fpr_rf, tpr_rf, label = "Random Forest")
            plt.plot([0, 1], [0, 1], linestyle="--", label="Random guess")
            plt.xlabel("False Positive Rate")
            plt.ylabel("True Positive Rate")
            plt.title("ROC Curve: 2025 Testing")
            plt.legend()
            plt.savefig("reports/roc_2025.png")
            plt.close()

            importance = pd.Series(rf.feature_importances_, index = features)
            top_importance = importance.sort_values(ascending = False).head(10)
            plt.figure(figsize = (8,4))
            top_importance.sort_values().plot(kind = "barh")
            plt.xlabel("Importance")
            plt.title("Top 10 Feature Importances for Random Forest, 2025")
            plt.savefig("reports/feature_importance_2025.png")
            plt.close()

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
    res = walk_forward(final, FEATURES)
    print(res)
    res.to_csv("reports/metrics_by_fold.csv", index = False)
    overall = res.groupby("model")[["accuracy", "precision", "recall", "roc_auc"]].mean()
    overall.to_csv("reports/overall_metrics.csv")

    ablation = walk_forward(final, NO_MACRO)
    print(ablation)
    ablation.to_csv("reports/ablation_no_macro_fold.csv", index = False)
    overall_avgs = ablation.groupby("model")[["accuracy", "precision", "recall", "roc_auc"]].mean()
    overall_avgs.to_csv("reports/overall_avgs_metrics.csv")
    
    tickers = load_tickers("configs/dow30.txt")
    api_key = load_api_key(".env")
    download_prices(tickers, "2015-01-01", "2026-11-01", "data/raw/prices")
    download_fred(series_ids=["DFF", "T10Y2Y", "VIXCLS"], api_key=api_key, start="2015-01-01", end="2026-11-01", folder="data/raw/fred")
    