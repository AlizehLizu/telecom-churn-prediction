# Data

- **generate_synthetic_telecom_data.py** – Generates 1000+ synthetic telecom customers and saves `sample_telecom_customers.csv`.
- **sample_telecom_customers.csv** – Sample dataset with columns:
  - `CustomerID`, `Age`, `Gender`, `Region`, `TenureMonths`, `PlanType`, `MonthlyCharges`, `DataUsageGB`, `Churn`

For prediction (API and dashboard), the CSV must include at least: `Age`, `Gender`, `Region`, `TenureMonths`, `PlanType`, `MonthlyCharges`, `DataUsageGB`. `CustomerID` and `Churn` are optional (Churn is only used for training).
