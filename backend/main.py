"""
Telecom Churn Prediction API.
Endpoints: /predict (CSV or JSON), /metrics, /recommendation.
"""

import io
from pathlib import Path

import pandas as pd
from fastapi import FastAPI, File, HTTPException, UploadFile
from fastapi.middleware.cors import CORSMiddleware

# Ensure backend is on path
_path = Path(__file__).resolve().parent
if str(_path) not in __import__("sys").path:
    __import__("sys").path.insert(0, str(_path))

from config import API_TITLE, API_VERSION
from inference import predict_with_ids, predict_proba
from recommendation import get_recommendation, get_recommendation_batch
from schemas import (
    PredictRequest,
    PredictResponse,
    MetricsResponse,
    RecommendationBatchResponse,
    RecommendationResponse,
)

app = FastAPI(title=API_TITLE, version=API_VERSION)
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)


def _metrics_from_file():
    """Load metrics from metrics.json if present."""
    p = _path / "models" / "metrics.json"
    if not p.exists():
        return None
    import json
    with open(p) as f:
        return json.load(f)


@app.get("/health")
def health():
    return {"status": "ok"}


@app.post("/predict", response_model=PredictResponse)
async def predict(file: UploadFile = File(None), body: PredictRequest = None):
    """
    Accept CSV file or JSON body with list of customers.
    Returns churn probability for each customer.
    """
    if file is not None:
        if not file.filename or not file.filename.lower().endswith(".csv"):
            raise HTTPException(400, "Upload must be a CSV file")
        content = await file.read()
        try:
            df = pd.read_csv(io.BytesIO(content))
        except Exception as e:
            raise HTTPException(400, f"Invalid CSV: {e}")
    elif body is not None:
        rows = [c.model_dump() for c in body.customers]
        df = pd.DataFrame(rows)
    else:
        raise HTTPException(400, "Provide either a CSV file or JSON body with 'customers'")
    required = ["Age", "Gender", "Region", "TenureMonths", "PlanType", "MonthlyCharges", "DataUsageGB"]
    missing = [c for c in required if c not in df.columns]
    if missing:
        raise HTTPException(400, f"Missing columns: {missing}")
    try:
        predictions = predict_with_ids(df)
    except Exception as e:
        raise HTTPException(500, str(e))
    return PredictResponse(predictions=predictions)


@app.get("/metrics", response_model=MetricsResponse)
def metrics():
    """Return model evaluation metrics (accuracy, precision, recall, ROC AUC)."""
    m = _metrics_from_file()
    if m is None:
        raise HTTPException(503, "Model not trained yet. Run backend/train.py first.")
    return MetricsResponse(**m)


@app.post("/recommendation", response_model=RecommendationBatchResponse)
async def recommendation(file: UploadFile = File(None), body: PredictRequest = None):
    """
    Accept CSV or JSON like /predict; returns churn probability and
    business-driven retention recommendation for each customer.
    """
    if file is not None:
        if not file.filename or not file.filename.lower().endswith(".csv"):
            raise HTTPException(400, "Upload must be a CSV file")
        content = await file.read()
        try:
            df = pd.read_csv(io.BytesIO(content))
        except Exception as e:
            raise HTTPException(400, f"Invalid CSV: {e}")
    elif body is not None:
        rows = [c.model_dump() for c in body.customers]
        df = pd.DataFrame(rows)
    else:
        raise HTTPException(400, "Provide either a CSV file or JSON body with 'customers'")
    required = ["Age", "Gender", "Region", "TenureMonths", "PlanType", "MonthlyCharges", "DataUsageGB"]
    missing = [c for c in required if c not in df.columns]
    if missing:
        raise HTTPException(400, f"Missing columns: {missing}")
    try:
        probs = predict_proba(df)
        recs = get_recommendation_batch(probs.tolist())
        return RecommendationBatchResponse(
            recommendations=[RecommendationResponse(**r) for r in recs]
        )
    except Exception as e:
        raise HTTPException(500, str(e))


@app.get("/recommendation/{probability:float}", response_model=RecommendationResponse)
def recommendation_by_probability(probability: float):
    """Get recommendation for a single churn probability (0–1)."""
    if not 0 <= probability <= 1:
        raise HTTPException(400, "Probability must be between 0 and 1")
    return RecommendationResponse(
        churn_probability=probability,
        recommendation=get_recommendation(probability),
    )
