"""
Customer segmentation script for churn risk.
- Segments customers into high, medium, low churn risk
"""
import pandas as pd
import numpy as np
import joblib

def segment_risk(probas, thresholds=(0.7, 0.4)):
    segments = np.where(probas >= thresholds[0], 'high',
                np.where(probas >= thresholds[1], 'medium', 'low'))
    return segments

if __name__ == "__main__":
    model = joblib.load("../outputs/random_forest_model.joblib")
    df = pd.read_csv("../data/engineered_data.csv")
    X = df.drop('churn', axis=1)
    probas = model.predict_proba(X)[:,1]
    df['churn_risk_score'] = probas
    df['churn_risk_segment'] = segment_risk(probas)
    df.to_csv("../outputs/churn_risk_scored.csv", index=False)
