"""
Business-driven retention recommendations based on churn probability.
"""


def get_recommendation(churn_probability: float) -> str:
    """
    Return retention recommendation by probability band:
    - > 80%: Offer 30% discount and free weekend data bundle
    - 50–80%: Offer 15% discount and loyalty points
    - < 50%: Send thank-you message and personalized tips
    """
    p = float(churn_probability)
    if p > 0.8:
        return "Offer 30% discount and free weekend data bundle"
    if p >= 0.5:
        return "Offer 15% discount and loyalty points"
    return "Send thank-you message and personalized tips"


def get_recommendation_batch(probabilities: list[float]) -> list[dict]:
    """Return list of { churn_probability, recommendation } for each probability."""
    return [
        {"churn_probability": round(p, 4), "recommendation": get_recommendation(p)}
        for p in probabilities
    ]
