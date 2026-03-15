# Deployment Guide – Telecom Churn Prediction Platform

## Local run with Docker Compose

1. **Generate sample data** (if not already present):
   ```bash
   python data/generate_synthetic_telecom_data.py
   ```
   This creates `data/sample_telecom_customers.csv`.

2. **Build and run**:
   ```bash
   docker-compose up --build
   ```
   - Frontend: http://localhost:3000  
   - Backend API: http://localhost:8000  
   - API docs: http://localhost:8000/docs  

3. **Optional – MLflow** (experiment tracking):
   ```bash
   docker-compose --profile mlflow up --build
   ```
   MLflow UI: http://localhost:5000  

---

## Local run without Docker

### Backend

```bash
cd backend
pip install -r requirements.txt
# From project root, ensure data exists:
python ../data/generate_synthetic_telecom_data.py
python train.py
uvicorn main:app --reload --port 8000
```

### Frontend

```bash
cd frontend
npm install
npm run dev
```

Open http://localhost:3000. Set `VITE_API_URL=http://localhost:8000` if the API is on another port/host (Vite proxy is configured for `/api` → `http://localhost:8000` by default).

---

## Cloud deployment

### Heroku

1. **Backend**
   - Add `Procfile`: `web: uvicorn main:app --host 0.0.0.0 --port $PORT`
   - Add `runtime.txt`: `python-3.11.x`
   - Deploy from `backend/` (or root with `heroku config:set PROJECT_PATH=backend` and adjust buildpack).
   - Run training (one-off or release phase): `heroku run python train.py` (with data in DB or S3; or bake model into build).

2. **Frontend**
   - Build: `npm run build` (set `VITE_API_URL` to your backend URL).
   - Serve `frontend/dist` with Heroku Static Buildpack or a small Node/nginx server.

### AWS

- **Backend**: Deploy FastAPI on ECS Fargate, Lambda (with container), or Elastic Beanstalk. Store model in S3; load at cold start or mount from S3.
- **Frontend**: Build with `VITE_API_URL` pointing to backend URL. Serve from S3 + CloudFront or Amplify.
- **Data**: Keep sample or real data in S3; training can run in ECS task or SageMaker.

### Azure

- **Backend**: Deploy to Azure Container Apps or App Service (custom container). Use Azure Blob for model/data.
- **Frontend**: Static Web Apps or Blob + CDN. Set `VITE_API_URL` to backend URL.

---

## Environment variables

| Variable       | Where    | Description                          |
|----------------|----------|--------------------------------------|
| `DATA_DIR`     | Backend  | Path to data directory (default: parent `data/`) |
| `VITE_API_URL` | Frontend | API base URL (e.g. `https://api.example.com` or leave empty for `/api` proxy) |

---

## MLflow integration

Training script logs to MLflow (run `train.py` with MLflow tracking server):

```bash
export MLFLOW_TRACKING_URI=http://localhost:5000
python backend/train.py
```

In Docker, point `MLFLOW_TRACKING_URI` to the `mlflow` service (e.g. `http://mlflow:5000`) when running training inside the backend container.
