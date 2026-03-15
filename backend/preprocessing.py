"""
Preprocessing pipeline: handle missing values, encode categoricals, scale numeric.
Fitted preprocessor is saved and loaded for inference.
"""

import joblib
import numpy as np
import pandas as pd
from sklearn.compose import ColumnTransformer
from sklearn.impute import SimpleImputer
from sklearn.pipeline import Pipeline
from sklearn.preprocessing import OneHotEncoder, StandardScaler

from config import PREPROCESSOR_PATH

# Column roles
ID_COL = "CustomerID"
TARGET_COL = "Churn"
CAT_COLS = ["Gender", "Region", "PlanType"]
NUM_COLS = ["Age", "TenureMonths", "MonthlyCharges", "DataUsageGB"]
FEATURE_COLS = CAT_COLS + NUM_COLS


def get_preprocessor():
    """
    Build preprocessing pipeline:
    - Numeric: impute median, standard scale
    - Categorical: impute constant 'missing', one-hot encode
    """
    num_pipe = Pipeline([
        ("imputer", SimpleImputer(strategy="median")),
        ("scaler", StandardScaler()),
    ])
    cat_pipe = Pipeline([
        ("imputer", SimpleImputer(strategy="constant", fill_value="missing")),
        ("onehot", OneHotEncoder(handle_unknown="ignore", sparse_output=False)),
    ])
    preprocessor = ColumnTransformer([
        ("num", num_pipe, NUM_COLS),
        ("cat", cat_pipe, CAT_COLS),
    ], remainder="drop")
    return preprocessor


def fit_preprocessor(df: pd.DataFrame) -> "ColumnTransformer":
    """Fit preprocessor on training data and save to disk."""
    X = df[FEATURE_COLS].copy()
    for c in NUM_COLS:
        if c in X.columns:
            X[c] = pd.to_numeric(X[c], errors="coerce")
    preprocessor = get_preprocessor()
    preprocessor.fit(X)
    PREPROCESSOR_PATH.parent.mkdir(parents=True, exist_ok=True)
    joblib.dump(preprocessor, PREPROCESSOR_PATH)
    return preprocessor


def load_preprocessor() -> "ColumnTransformer":
    """Load fitted preprocessor from disk."""
    return joblib.load(PREPROCESSOR_PATH)


def transform(df: pd.DataFrame, preprocessor: "ColumnTransformer" = None) -> np.ndarray:
    """
    Transform raw dataframe to model-ready features.
    If preprocessor is None, load from disk.
    """
    if preprocessor is None:
        preprocessor = load_preprocessor()
    X = df[FEATURE_COLS].copy()
    for c in NUM_COLS:
        if c in X.columns:
            X[c] = pd.to_numeric(X[c], errors="coerce")
    return preprocessor.transform(X)


def prepare_training_data(df: pd.DataFrame):
    """Return (X, y) for training; fit preprocessor and transform X."""
    df = df.dropna(subset=[TARGET_COL])
    y = df[TARGET_COL].astype(int)
    preprocessor = fit_preprocessor(df)
    X = transform(df, preprocessor)
    return X, y, preprocessor
