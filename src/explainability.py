"""
Model explainability script for insurance churn prediction.
- Provides feature importances and SHAP explanations
"""
import pandas as pd
import shap
import joblib

def explain_model(model, X):
    explainer = shap.Explainer(model, X)
    shap_values = explainer(X)
    shap.summary_plot(shap_values, X)
    return shap_values

def get_feature_importance(model, X):
    if hasattr(model, 'feature_importances_'):
        importances = model.feature_importances_
        return pd.Series(importances, index=X.columns).sort_values(ascending=False)
    return None

if __name__ == "__main__":
    model = joblib.load("../outputs/random_forest_model.joblib")
    df = pd.read_csv("../data/engineered_data.csv")
    X = df.drop('churn', axis=1)
    shap_values = explain_model(model, X)
    importances = get_feature_importance(model, X)
    print(importances)
