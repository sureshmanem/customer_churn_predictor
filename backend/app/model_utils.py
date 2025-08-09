import joblib
import pandas as pd
import numpy as np
import os

def load_model(model_path):
    return joblib.load(model_path)

def load_encoder(encoder_path):
    return joblib.load(encoder_path)

def preprocess_input(data, encoder, feature_order):
    # data: dict or DataFrame
    df = pd.DataFrame([data]) if isinstance(data, dict) else data.copy()
    # Apply encoder (e.g., pd.get_dummies) and align columns
    df = encoder.transform(df)
    # Ensure column order matches training
    df = df.reindex(columns=feature_order, fill_value=0)
    return df
