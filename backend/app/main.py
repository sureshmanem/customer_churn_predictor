
from fastapi import FastAPI, Request
from fastapi.middleware.cors import CORSMiddleware
from pydantic import BaseModel
import numpy as np
import pandas as pd
import joblib
import os
from . import model_utils, model_config

app = FastAPI()

# Allow CORS for frontend
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

class ChurnInput(BaseModel):
    Age: int
    Gender: str
    Tenure: int
    UsageFrequency: int
    SupportCalls: int
    PaymentDelay: int
    SubscriptionType: str
    ContractLength: str
    TotalSpend: int
    LastInteraction: int

# Load model, encoder, and feature order at startup
model = None
encoder = None
feature_order = None

@app.on_event("startup")
def load_artifacts():
    global model, encoder, feature_order
    model = model_utils.load_model(os.path.join(os.path.dirname(__file__), model_config.MODEL_PATH))
    encoder = model_utils.load_encoder(os.path.join(os.path.dirname(__file__), model_config.ENCODER_PATH))
    with open(os.path.join(os.path.dirname(__file__), model_config.FEATURE_ORDER_PATH)) as f:
        feature_order = [line.strip() for line in f]

@app.post("/predict")
def predict_churn(input: ChurnInput):
    # Prepare input as DataFrame and preprocess
    data = input.dict()
    X = model_utils.preprocess_input(data, encoder, feature_order)
    # Predict churn probability
    pred_proba = model.predict_proba(X)[:,1][0]
    if pred_proba >= 0.7:
        risk = 'high'
    elif pred_proba >= 0.4:
        risk = 'medium'
    else:
        risk = 'low'
    return {
        "churn_probability": round(float(pred_proba), 3),
        "churn_risk_segment": risk
    }
