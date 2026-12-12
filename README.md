# CM2604 Telco Customer Churn

This project uses customer account and service information to predict whether a customer will leave their telecom provider. The first step checks the CSV and summarises the target variable, `Churn`.

## Run the dataset check

1. Download and extract `WA_Fn-UseC_-Telco-Customer-Churn.csv` from the [Telco Customer Churn dataset](https://www.kaggle.com/datasets/blastchar/telco-customer-churn) specified in the coursework brief.
2. Create a `data` folder in the project and put the CSV there.
3. Run these commands from the project folder using Python 3.13.

   ```powershell
   python -m pip install -r requirements.txt
   python inspect_dataset.py
   ```

   You can also pass a path to a CSV stored elsewhere.

   ```powershell
   python inspect_dataset.py "C:\path\to\Telco-Customer-Churn.csv"
   ```

The script reports the dataset size, exact duplicate rows, repeated customer IDs, columns with missing values, and the number and percentage of customers in each churn class. It leaves the original CSV untouched.
