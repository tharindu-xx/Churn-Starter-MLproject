"""Prepare customer records and describe the dataset."""

import numpy as np
import pandas as pd


NUMERIC_COLUMNS = ["tenure", "MonthlyCharges", "TotalCharges"]
AUDIT_COLUMNS = ["gender", "SeniorCitizen"]


def prepare_dataset(raw):
    """Apply fixed cleaning rules. Learned preprocessing happens in the model."""
    missing_columns = set(AUDIT_COLUMNS) - set(raw.columns)
    if missing_columns:
        raise ValueError(f"Missing subgroup columns: {', '.join(sorted(missing_columns))}")
    data = raw.copy()
    for column in data.select_dtypes(include=["object", "string"]).columns:
        data[column] = data[column].str.strip().replace("", pd.NA)

    for column in NUMERIC_COLUMNS:
        data[column] = pd.to_numeric(data[column], errors="raise")

    duplicate_rows = int(data.duplicated().sum())
    data = data.drop_duplicates().reset_index(drop=True)
    if data["customerID"].isna().any() or data["customerID"].duplicated().any():
        raise ValueError("Each customer must have one record with a unique customer ID.")
    return data, duplicate_rows


def model_inputs(data):
    """Return model inputs and the churn label as 0 (No) or 1 (Yes)."""
    features = data.drop(columns=["customerID", "Churn"]).copy()
    categorical = features.columns.difference(NUMERIC_COLUMNS)
    for column in categorical:
        values = features[column].astype("string").astype(object)
        features[column] = values.where(values.notna(), np.nan)
    return features, data["Churn"].map({"No": 0, "Yes": 1}).astype(int)