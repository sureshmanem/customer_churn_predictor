# Insurance Policyholder Churn Prediction

This project builds a machine learning model to predict the likelihood that an insurance policyholder will not renew their policy. The model supports customer retention and optimizes renewal strategies.

## Project Structure
- `data/` — Raw and processed data files
- `notebooks/` — Jupyter notebooks for exploration and prototyping
- `src/` — Source code for data processing, feature engineering, modeling, evaluation, and explainability
- `outputs/` — Model artifacts, reports, and results
- `docs/` — Documentation and guidelines

## Getting Started
1. Install dependencies:
   ```bash
   pip install -r requirements.txt
   ```
2. Place your data files in the `data/` folder.
3. Use the notebooks in `notebooks/` or scripts in `src/` to run the pipeline.

## Key Features
- Feature engineering for claims, premiums, payments, tenure, and renewals
- Multiple model benchmarks (logistic regression, random forest, boosting, etc.)
- Churn risk scoring and segmentation
- Model interpretability (feature importances, SHAP)
- Business insights and actionable outputs

## Retraining & Deployment
- Update data in `data/` and rerun the pipeline for retraining.
- See `docs/` for integration and compliance guidelines.
