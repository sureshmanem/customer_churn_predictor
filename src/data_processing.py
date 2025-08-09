"""
Data processing script for insurance churn prediction.
- Loads and cleans data
- Handles missing values and encodes categorical variables
"""
import pandas as pd
from sklearn.model_selection import train_test_split

def load_data(filepath):
    df = pd.read_csv(filepath)
    return df

def preprocess_data(df):
    # Example: fill missing values, encode categoricals
    df = df.fillna(0)
    df = pd.get_dummies(df)
    return df

def split_data(df, target_col, test_size=0.2, random_state=42):
    X = df.drop(target_col, axis=1)
    y = df[target_col]
    return train_test_split(X, y, test_size=test_size, random_state=random_state)

if __name__ == "__main__":
    # Example usage
    df = load_data("../data/your_data.csv")
    df = preprocess_data(df)
    X_train, X_val, y_train, y_val = split_data(df, target_col="churn")
