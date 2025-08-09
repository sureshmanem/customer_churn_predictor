"""
Model training and evaluation script for insurance churn prediction.
- Trains and benchmarks multiple models
- Outputs churn risk scores and segments
"""
import pandas as pd
from sklearn.linear_model import LogisticRegression
from sklearn.ensemble import RandomForestClassifier
from xgboost import XGBClassifier
from lightgbm import LGBMClassifier
from catboost import CatBoostClassifier
from sklearn.metrics import roc_auc_score, precision_score, recall_score, f1_score
import joblib

def train_models(X_train, y_train):
    models = {
        'logistic_regression': LogisticRegression(max_iter=1000),
        'random_forest': RandomForestClassifier(),
        'xgboost': XGBClassifier(use_label_encoder=False, eval_metric='logloss'),
        'lightgbm': LGBMClassifier(),
        'catboost': CatBoostClassifier(verbose=0)
    }
    for name, model in models.items():
        model.fit(X_train, y_train)
    return models

def evaluate_models(models, X_val, y_val):
    results = {}
    for name, model in models.items():
        y_pred = model.predict(X_val)
        y_proba = model.predict_proba(X_val)[:,1]
        results[name] = {
            'AUC-ROC': roc_auc_score(y_val, y_proba),
            'Precision': precision_score(y_val, y_pred),
            'Recall': recall_score(y_val, y_pred),
            'F1': f1_score(y_val, y_pred)
        }
    return results

def save_model(model, path):
    joblib.dump(model, path)

if __name__ == "__main__":
    # Example usage
    df = pd.read_csv("../data/engineered_data.csv")
    X = df.drop('churn', axis=1)
    y = df['churn']
    from sklearn.model_selection import train_test_split
    X_train, X_val, y_train, y_val = train_test_split(X, y, test_size=0.2, random_state=42)
    models = train_models(X_train, y_train)
    results = evaluate_models(models, X_val, y_val)
    print(results)
    save_model(models['random_forest'], "../outputs/random_forest_model.joblib")
