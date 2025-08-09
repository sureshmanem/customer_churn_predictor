# Backend API for Churn Prediction

## Setup

1. Install dependencies:
   ```bash
   pip install -r requirements.txt
   ```
2. Run the API server:
   ```bash
   uvicorn app.main:app --reload
   ```

## Endpoint
- `POST /predict` — Accepts customer data and returns churn probability and risk segment.

## Notes
- Replace the mock prediction logic in `main.py` with your trained model and preprocessing pipeline for production use.
- CORS is enabled for all origins to allow frontend integration.
