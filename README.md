# Telco Customer Churn Prediction

This CM2604 Machine Learning coursework project predicts whether a telecom customer will leave their provider. The analysis uses the [IBM Telco Customer Churn dataset](https://www.kaggle.com/datasets/blastchar/telco-customer-churn), which contains 7,043 customer records.

## How to run

1. Open [CM2604_Telco_Churn.ipynb](CM2604_Telco_Churn.ipynb) in Jupyter or VS Code.
2. Install the packages in the Python environment you use for the notebook.

   ```bash
   python -m pip install pandas matplotlib scikit-learn ipykernel
   ```

3. Select that Python environment as your kernel and choose **Run All**. The notebook downloads the IBM dataset if no local CSV is present. To run offline, put `WA_Fn-UseC_-Telco-Customer-Churn.csv` beside the notebook or set `CSV_PATH` in the first code cell.

## What the notebook covers

- **Task 1 | Explore the data.** Check missing values and duplicates, then plot how churn varies by contract type, tenure and monthly charges.
- **Task 2 | Train and compare models.** Clean the data, encode categories, scale features where needed and check whether an engineered service count helps. Compare baseline and tuned versions of K-Nearest Neighbours (KNN), Logistic Regression and Random Forest. Tuning uses five-fold stratified cross-validation, and all models are evaluated on the same held-out test set.
- **Task 3 | Consider AI ethics.** Compare error rates across customer groups and discuss how to monitor the model after deployment.

## Main result

Tuned Logistic Regression had the highest test F1 score (**0.613**) and detected **78.3%** of the customers who churned. It caught more churners than baseline Logistic Regression and also flagged more customers who stayed. The notebook includes the full comparison, ROC curves and a confusion matrix.
