"""
Application and ML configuration.
"""

import os
from pathlib import Path

# Paths (DATA_DIR can be overridden via env, e.g. in Docker)
BASE_DIR = Path(__file__).resolve().parent
DATA_DIR = Path(os.environ.get("DATA_DIR", str(BASE_DIR.parent / "data")))
MODEL_DIR = BASE_DIR / "models"
SAMPLE_CSV = DATA_DIR / "sample_telecom_customers.csv"
MODEL_PATH = MODEL_DIR / "churn_model.joblib"
PREPROCESSOR_PATH = MODEL_DIR / "preprocessor.joblib"

# Model
MODEL_TYPE = "xgboost"  # or "random_forest"
RANDOM_STATE = 42
TEST_SIZE = 0.2

# API
API_TITLE = "Telecom Churn Prediction API"
API_VERSION = "1.0.0"

# Ensure model directory exists
MODEL_DIR.mkdir(parents=True, exist_ok=True)
