import pandas as pd
import numpy as np
from sklearn.model_selection import train_test_split
from sklearn.preprocessing import LabelEncoder, StandardScaler

def preprocess_data(df):
    """
    Cleans and prepares data for the ML model.
    """
    print("Preprocessing data...")
    
    # Handle missing values (if any)
    # The Adult dataset often has '?' for missing values
    df = df.replace('?', np.nan)
    df = df.dropna()
    
    # Identify target and features
    # 'class' is the Target in this OpenML dataset (>50K vs <=50K)
    target_col = 'class'
    X = df.drop(columns=[target_col])
    y = df[target_col]
    
    # Label Encode the Target
    le = LabelEncoder()
    y = le.fit_transform(y)
    
    # Categorical Columns Encoding (using Pandas dummies for simplicity/robustness)
    X = pd.get_dummies(X, drop_first=True)
    
    # Split Data
    X_train, X_test, y_train, y_test = train_test_split(X, y, test_size=0.2, random_state=42)
    
    # Scaling
    scaler = StandardScaler()
    X_train_scaled = scaler.fit_transform(X_train)
    X_test_scaled = scaler.transform(X_test)
    
    return X_train_scaled, X_test_scaled, y_train, y_test, X.columns, le, scaler

if __name__ == "__main__":
    # Test loading and preprocessing
    from data_loader import load_census_data
    df = load_census_data()
    X_train, X_test, y_train, y_test, cols, le = preprocess_data(df)
    print(f"Preprocessed X_train shape: {X_train.shape}")
