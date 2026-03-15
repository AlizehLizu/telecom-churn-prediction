"""
Model training script: train XGBoost (or Random Forest), evaluate, save model and metrics.
Uses MLflow for experiment tracking.
"""

import json
import sys
from pathlib import Path

import joblib
import mlflow
import mlflow.sklearn
import mlflow.xgboost
import pandas as pd
from sklearn.ensemble import RandomForestClassifier
from sklearn.metrics import (
    accuracy_score,
    precision_score,
    recall_score,
    roc_auc_score,
)
from sklearn.model_selection import train_test_split
from xgboost import XGBClassifier

# Add backend to path when run as script
sys.path.insert(0, str(Path(__file__).resolve().parent))

from config import (
    DATA_DIR,
    MODEL_PATH,
    MODEL_TYPE,
    RANDOM_STATE,
    SAMPLE_CSV,
    TEST_SIZE,
)
from preprocessing import FEATURE_COLS, prepare_training_data


def load_data() -> pd.DataFrame:
    """Load sample telecom CSV."""
    if not SAMPLE_CSV.exists():
        raise FileNotFoundError(
            f"Dataset not found: {SAMPLE_CSV}. Run data/generate_synthetic_telecom_data.py first."
        )
    return pd.read_csv(SAMPLE_CSV)


def get_model():
    """Return classifier instance by config."""
    if MODEL_TYPE == "xgboost":
        return XGBClassifier(
            random_state=RANDOM_STATE,
            use_label_encoder=False,
            eval_metric="logloss",
            n_estimators=100,
            max_depth=6,
        )
    return RandomForestClassifier(
        n_estimators=100,
        max_depth=12,
        random_state=RANDOM_STATE,
    )


def train_and_evaluate():
    """Train model, compute metrics, save artifact and metrics JSON."""
    df = load_data()
    X, y, _ = prepare_training_data(df)
    X_train, X_test, y_train, y_test = train_test_split(
        X, y, test_size=TEST_SIZE, random_state=RANDOM_STATE, stratify=y
    )

    model = get_model()

    with mlflow.start_run(run_name=f"churn_{MODEL_TYPE}"):
        model.fit(X_train, y_train)
        y_pred = model.predict(X_test)
        y_proba = model.predict_proba(X_test)[:, 1]

        metrics = {
            "accuracy": float(accuracy_score(y_test, y_pred)),
            "precision": float(precision_score(y_test, y_pred, zero_division=0)),
            "recall": float(recall_score(y_test, y_pred, zero_division=0)),
            "roc_auc": float(roc_auc_score(y_test, y_proba)),
        }
        mlflow.log_metrics(metrics)
        mlflow.log_param("model_type", MODEL_TYPE)

        if MODEL_TYPE == "xgboost":
            mlflow.xgboost.log_model(model, "model")
        else:
            mlflow.sklearn.log_model(model, "model")

    # Save model to fixed path for API
    MODEL_PATH.parent.mkdir(parents=True, exist_ok=True)
    joblib.dump(model, MODEL_PATH)

    metrics_path = MODEL_PATH.parent / "metrics.json"
    with open(metrics_path, "w") as f:
        json.dump(metrics, f, indent=2)
    print("Metrics:", metrics)
    print(f"Model saved to {MODEL_PATH}")
    return metrics


if __name__ == "__main__":
    train_and_evaluate()
