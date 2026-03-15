"""
Pydantic schemas for API request/response.
"""

from typing import Any

from pydantic import BaseModel, Field


class CustomerRecord(BaseModel):
    """Single customer for JSON predict input."""
    CustomerID: str | None = None
    Age: int
    Gender: str
    Region: str
    TenureMonths: int
    PlanType: str
    MonthlyCharges: float
    DataUsageGB: float


class PredictRequest(BaseModel):
    """JSON body for /predict: list of customers."""
    customers: list[CustomerRecord] = Field(..., min_length=1)


class PredictResponse(BaseModel):
    """Response for /predict."""
    predictions: list[dict[str, Any]]


class MetricsResponse(BaseModel):
    """Model evaluation metrics."""
    accuracy: float
    precision: float
    recall: float
    roc_auc: float


class RecommendationResponse(BaseModel):
    """Single recommendation."""
    churn_probability: float
    recommendation: str


class RecommendationBatchResponse(BaseModel):
    """Batch recommendations."""
    recommendations: list[RecommendationResponse]
