"""
Synthetic Telecom Customer Dataset Generator.

Generates 1000+ customers with features: CustomerID, Age, Gender, Region,
TenureMonths, PlanType, MonthlyCharges, DataUsageGB, Churn.
Saves to sample_telecom_customers.csv for training and demo.
"""

import random
from pathlib import Path

import pandas as pd
import numpy as np


def set_seed(seed: int = 42) -> None:
    """Set random seeds for reproducibility."""
    random.seed(seed)
    np.random.seed(seed)


def generate_synthetic_telecom_data(n_customers: int = 1200) -> pd.DataFrame:
    """
    Generate synthetic telecom customer data with realistic churn patterns.

    Churn is influenced by: tenure (lower = higher churn), monthly charges,
    data usage, plan type, and region (simulated).
    """
    set_seed(42)

    regions = ["North", "South", "East", "West"]
    plan_types = ["Basic", "Standard", "Premium", "Unlimited"]
    genders = ["Male", "Female"]

    data = []
    for i in range(1, n_customers + 1):
        age = int(np.clip(np.random.normal(38, 12), 18, 75))
        gender = random.choice(genders)
        region = random.choice(regions)
        tenure_months = int(np.clip(np.random.exponential(24), 1, 72))
        plan_type = random.choices(
            plan_types,
            weights=[0.25, 0.35, 0.25, 0.15],
            k=1,
        )[0]

        # Monthly charges by plan (with noise)
        base_charges = {
            "Basic": 35,
            "Standard": 55,
            "Premium": 85,
            "Unlimited": 120,
        }
        monthly_charges = base_charges[plan_type] + np.random.normal(0, 5)
        monthly_charges = max(20, min(150, round(monthly_charges, 2)))

        # Data usage (GB) - higher plans use more
        usage_means = {"Basic": 8, "Standard": 25, "Premium": 60, "Unlimited": 120}
        data_usage_gb = np.clip(
            np.random.exponential(usage_means[plan_type]) + np.random.normal(0, 5),
            0.5,
            200,
        )
        data_usage_gb = round(data_usage_gb, 2)

        # Churn probability: higher for short tenure, high charges, low usage
        tenure_factor = 1.0 - (tenure_months / 72) * 0.4  # longer tenure = lower churn
        charge_factor = (monthly_charges - 30) / 100  # higher charges = more churn
        usage_factor = 0.5 - (data_usage_gb / 150) * 0.3  # low usage = more churn
        region_bias = {"North": 0.0, "South": 0.05, "East": -0.03, "West": 0.02}
        churn_prob = 0.2 + tenure_factor * 0.3 + charge_factor * 0.2 + usage_factor + region_bias[region]
        churn_prob = np.clip(churn_prob + np.random.normal(0, 0.1), 0.05, 0.95)
        churn = 1 if random.random() < churn_prob else 0

        data.append({
            "CustomerID": f"C{10000 + i}",
            "Age": age,
            "Gender": gender,
            "Region": region,
            "TenureMonths": tenure_months,
            "PlanType": plan_type,
            "MonthlyCharges": monthly_charges,
            "DataUsageGB": data_usage_gb,
            "Churn": churn,
        })

    return pd.DataFrame(data)


def main() -> None:
    """Generate dataset and save to data/sample_telecom_customers.csv."""
    script_dir = Path(__file__).resolve().parent
    out_path = script_dir / "sample_telecom_customers.csv"
    n = 1200

    df = generate_synthetic_telecom_data(n_customers=n)
    df.to_csv(out_path, index=False)
    churn_rate = df["Churn"].mean() * 100
    print(f"Generated {len(df)} customers -> {out_path}")
    print(f"Churn rate: {churn_rate:.1f}%")


if __name__ == "__main__":
    main()
