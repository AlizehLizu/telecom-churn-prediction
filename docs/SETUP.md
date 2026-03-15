# Setup Instructions

## Prerequisites

- **Python 3.10+** (backend)
- **Node.js 18+** and npm (frontend)
- **Docker & Docker Compose** (optional, for full stack)

## Quick start (Docker)

```bash
# 1. Generate sample data
python data/generate_synthetic_telecom_data.py

# 2. Run entire stack
docker-compose up --build

# 3. Open dashboard
# http://localhost:3000
# Upload data/sample_telecom_customers.csv to see predictions.
```

## Manual setup

### 1. Synthetic dataset

```bash
python data/generate_synthetic_telecom_data.py
```

Output: `data/sample_telecom_customers.csv` (1200 rows).

### 2. Backend

```bash
cd backend
pip install -r requirements.txt
python train.py   # trains model and writes backend/models/
uvicorn main:app --reload --port 8000
```

API: http://localhost:8000  
Docs: http://localhost:8000/docs  

### 3. Frontend

```bash
cd frontend
npm install
npm run dev
```

Dashboard: http://localhost:3000  

Frontend proxies `/api` to `http://localhost:8000` in development. For a different backend URL, create `frontend/.env.local`:

```
VITE_API_URL=http://localhost:8000
```

## Project layout

- `backend/` – FastAPI app, training, inference, preprocessing  
- `frontend/` – React (Vite) dashboard  
- `data/` – Data generator script and sample CSV  
- `docs/` – README, setup, deployment  
- `docker-compose.yml` – Backend + frontend (+ optional MLflow)

## Training

- **Data**: CSV with columns  
  `CustomerID, Age, Gender, Region, TenureMonths, PlanType, MonthlyCharges, DataUsageGB, Churn`
- **Command**: `python backend/train.py` (from repo root or `backend/` with `DATA_DIR` set if needed).
- **Output**: `backend/models/churn_model.joblib`, `preprocessor.joblib`, `metrics.json`.
