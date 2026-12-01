Stock Market Project

This project creates a data pipeline used to collect real-world financial data to test and train a model that can predict the stock market.

Structure:
- configs/: Contains the list of the 31 tickers
- data/: Contains the raw data (from FRED and Dow 30 tickers), and the cleaned data
- reports/: Contains ablation data, figures of the importances and roc curve, metrics for logistic regression and random forest (overall and by fold, or one round of training/testing)
- src/: Includes download.py (used to read the tickers and API key), model.py (performs training and testing), and prepare.py (cleans the data)
- tests/: Checks if the data is correct and runs

Setup:
- Installed packages are listen in pyproject.toml
- Get (free) API Key from FRED and put it in a .env file

How to run:
- In the terminal, type (don't type the quotations with it) "python src/model.py" the output should include the tables for the full model, ablation, and the plots in the reports folder.

How to test:
- In the terminal run "python tests/test_data.py". If all tests are passed, you should get a "All tests passed." message.

Outputs:
- ablation_no_macro_fold.csv
- feature_importance_2025.png
- metrics_by_fold.csv
- overall_avgs_metrics.csv
- overall_metrics.csv
- roc_2025.png

Resources:
- https://www.geeksforgeeks.org/software-engineering/overview-of-data-pipeline/
- https://www.geeksforgeeks.org/python/python-pandas-dataframe-rolling/
- Notebooks: ColabIntroData, WebScraping, Recursion, DataStructures1, DataStructures2, ABTesting, Regression, and model_eval
- Disclosure: Claude helped me better plan the steps I took to work on the project, find and taught me to fix errors I could not find myself, explain some pandas tools not covered in class (such as .rolling, .groupby, .shift). Everything was typed, ran, and debugged by myself. I realize I should have asked before using AI. It didn't occur to me until close to the deadline, and I'm sorry for not checking first. I take responsibility for not checking first and understand if this affects my grade.