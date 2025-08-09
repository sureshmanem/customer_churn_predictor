# Modeling Pipeline Documentation

## Overview
This document describes the end-to-end pipeline for predicting insurance policyholder churn, including data processing, feature engineering, modeling, evaluation, explainability, and customer segmentation.

## Steps
1. **Data Processing** (`src/data_processing.py`)
   - Load and clean data
   - Handle missing values, encode categoricals
   - Split into training/validation sets

2. **Feature Engineering** (`src/feature_engineering.py`)
   - Create features: claims, premium changes, payment delays, tenure, etc.
   - Save engineered data

3. **Modeling** (`src/modeling.py`)
   - Train and benchmark models (logistic regression, random forest, boosting, etc.)
   - Evaluate with AUC-ROC, Precision, Recall, F1
   - Save best model

4. **Explainability** (`src/explainability.py`)
   - Feature importances
   - SHAP explanations

5. **Customer Segmentation** (`src/segment_customers.py`)
   - Assign churn risk scores and segments (high/medium/low)
   - Output scored data

## Retraining Guidelines
- Update data in `data/`
- Rerun scripts in order above
- Review outputs and update models as needed

## Compliance
- Ensure all data is anonymized
- Follow data privacy and security best practices

---
For more details, see the README.md and script docstrings.
