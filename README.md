# Telecom Churn Prediction Platform

A full-stack platform that predicts which telecom customers are likely to churn and surfaces **business-driven retention recommendations** in a React dashboard. The backend uses an ML model (XGBoost) trained on synthetic telecom data and exposes REST APIs for prediction, metrics, and recommendations.

---

## Features

- **Churn prediction** – XGBoost (or Random Forest) model with preprocessing: missing values, categorical encoding, numeric scaling  
- **REST API** – FastAPI backend with:
  - **`POST /predict`** – CSV or JSON input → churn probability per customer  
  - **`GET /metrics`** – Model KPIs (accuracy, precision, recall, ROC AUC)  
  - **`POST /recommendation`** – Same input as predict → retention recommendation per customer  
- **Retention rules** (probability-based):
  - **> 80%** → Offer 30% discount and free weekend data bundle  
  - **50–80%** → Offer 15% discount and loyalty points  
  - **< 50%** → Send thank-you message and personalized tips  
- **React dashboard** – Upload CSV, view high-risk list, churn distribution chart, KPIs, filters (Region, Plan, Data usage)  
- **Synthetic data** – Generator script for 1000+ customers; output: `sample_telecom_customers.csv`  
- **Docker** – Dockerfile for backend and frontend; Docker Compose to run the system locally  
- **MLflow** – Optional experiment tracking; training script logs runs  
- **Deployment** – Docs for Heroku, AWS, Azure  

---

## Project structure

```
├── backend/                 # FastAPI, ML training & inference
│   ├── main.py              # API endpoints
│   ├── train.py             # Training + MLflow logging
│   ├── inference.py         # Model loading & predict
│   ├── preprocessing.py     # Preprocessor fit/transform
│   ├── recommendation.py    # Retention rules
│   ├── config.py
│   ├── schemas.py
│   ├── requirements.txt
│   ├── Dockerfile
│   └── models/              # churn_model.joblib, preprocessor.joblib, metrics.json
├── frontend/                # React (Vite) dashboard
│   ├── src/
│   │   ├── App.jsx
│   │   ├── components/      # Dashboard, Upload, Charts, Table, Filters
│   │   └── main.jsx
│   ├── package.json
│   ├── vite.config.js
│   └── Dockerfile
├── data/
│   ├── generate_synthetic_telecom_data.py
│   └── sample_telecom_customers.csv
├── docs/
│   ├── SETUP.md
│   └── DEPLOYMENT.md
├── docker-compose.yml
├── .gitignore
└── README.md
```

---

## Installation

### Option A: Docker (recommended)

1. **Generate sample data** (if you don’t have it yet):
   ```bash
   python data/generate_synthetic_telecom_data.py
   ```

2. **Run the stack**:
   ```bash
   docker-compose up --build
   ```

3. Open:
   - **Dashboard**: http://localhost:3000  
   - **API docs**: http://localhost:8000/docs  

The backend will train the model on first start if `data/sample_telecom_customers.csv` is present and no model exists.

### Option B: Local (no Docker)

See **[docs/SETUP.md](docs/SETUP.md)** for step-by-step backend and frontend setup (Python venv, `pip install`, `npm install`, training, and running dev servers).

---

## Usage

1. **Dashboard**  
   - Open http://localhost:3000  
   - Upload a CSV with columns: `CustomerID, Age, Gender, Region, TenureMonths, PlanType, MonthlyCharges, DataUsageGB`  
   - Use the sample file: `data/sample_telecom_customers.csv`  

2. **Results**  
   - **KPIs**: Total customers, average predicted churn %, high-risk count, and (if available) model accuracy and ROC AUC  
   - **Churn chart**: Distribution of churn probability (e.g. 0–20%, 20–40%, …)  
   - **High-risk table**: Customers with churn probability ≥ 50%, with recommendation  
   - **Filters**: Region, Plan type, Data usage (min/max GB)  
   - **Retention recommendations**: Summary by probability band  

3. **API**  
   - **Predict**: `POST /predict` with CSV file or JSON `{ "customers": [ ... ] }`  
   - **Metrics**: `GET /metrics`  
   - **Recommendations**: `POST /recommendation` with same input as predict  

---

## Screenshots

*After running the app, add a screenshot of the dashboard here (e.g. `docs/screenshot-dashboard.png`).*

- Dashboard with uploaded data: KPI cards, churn bar chart, high-risk table, and retention recommendations.

---

## Deployment

- **Local**: `docker-compose up` (see above).  
- **Cloud**: See **[docs/DEPLOYMENT.md](docs/DEPLOYMENT.md)** for Heroku, AWS, and Azure (containers, env vars, and optional MLflow).

---

## Extras

- **.gitignore** – Python, Node, Docker, MLflow, env files  
- **Modular, commented code** – Backend and frontend split into clear modules  
- **CI/CD** – Optional GitHub Actions under `.github/workflows/` (build/test/deploy)  

---

## GitHub & CV

To put this project on GitHub and add a link on your CV (so recruiters can see the code and optionally a live demo), see **[docs/GITHUB_AND_CV.md](docs/GITHUB_AND_CV.md)**.

---

## License

MIT (or your chosen license).
