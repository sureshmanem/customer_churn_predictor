"""
Feature engineering script for insurance churn prediction.
- Creates features: claims, premium changes, payment delays, tenure, etc.
"""
import pandas as pd

def engineer_features(df):
    # Example engineered features
    df['num_claims'] = df['claims_history'].apply(lambda x: len(str(x).split(';')) if pd.notnull(x) else 0)
    df['claim_frequency'] = df['num_claims'] / (df['customer_tenure'] + 1)
    df['premium_change'] = df['premium_current'] - df['premium_previous']
    df['payment_delay'] = df['payment_due_date'] - df['payment_date']
    # Add more as needed
    return df

if __name__ == "__main__":
    df = pd.read_csv("../data/your_data.csv")
    df = engineer_features(df)
    df.to_csv("../data/engineered_data.csv", index=False)
