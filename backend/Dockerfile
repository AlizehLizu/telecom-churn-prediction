# Telecom Churn Backend
FROM python:3.11-slim

WORKDIR /app

# Install dependencies
COPY requirements.txt .
RUN pip install --no-cache-dir -r requirements.txt

# Application code
COPY config.py .
COPY preprocessing.py .
COPY recommendation.py .
COPY inference.py .
COPY schemas.py .
COPY main.py .
COPY train.py .

# Data and models (mounted or copied)
RUN mkdir -p /app/data /app/models

# Optional: copy sample data and train on build (uncomment to pre-train)
# COPY ../data/sample_telecom_customers.csv /app/data/
# RUN python train.py

EXPOSE 8000
CMD ["uvicorn", "main:app", "--host", "0.0.0.0", "--port", "8000"]
