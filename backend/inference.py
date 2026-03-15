"""
Inference: load model and preprocessor, return churn probabilities for input data.
"""

from pathlib import Path

import joblib
import numpy as np
import pandas as pd

# Allow running from project root or backend
_backend = Path(__file__).resolve().parent
if str(_backend) not in __import__("sys").path:
    __import__("sys").path.insert(0, str(_backend))

from config import MODEL_PATH, PREPROCESSOR_PATH
from preprocessing import load_preprocessor, transform

_model = None
_preprocessor = None


def load_model():
    """Lazy-load model from disk."""
    global _model
    if _model is None:
        _model = joblib.load(MODEL_PATH)
    return _model


def get_preprocessor():
    """Lazy-load preprocessor."""
    global _preprocessor
    if _preprocessor is None:
        _preprocessor = load_preprocessor()
    return _preprocessor


def predict_proba(df: pd.DataFrame) -> np.ndarray:
    """
    Return churn probability (class 1) for each row.
    df must contain: Age, Gender, Region, TenureMonths, PlanType, MonthlyCharges, DataUsageGB.
    """
    model = load_model()
    prep = get_preprocessor()
    X = transform(df, prep)
    return model.predict_proba(X)[:, 1]


def predict_with_ids(df: pd.DataFrame):
    """
    Return list of dicts: [{ customer_id, churn_probability }, ...].
    Preserves CustomerID if present; otherwise uses index.
    """
    ids = df["CustomerID"].tolist() if "CustomerID" in df.columns else [str(i) for i in range(len(df))]
    probs = predict_proba(df)
    return [{"customer_id": cid, "churn_probability": round(float(p), 4)} for cid, p in zip(ids, probs)]
