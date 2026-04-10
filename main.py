import sys
import os

# Add src to path
sys.path.append(os.path.join(os.getcwd(), 'src'))

from data_loader import load_census_data
from preprocess import preprocess_data
from train import train_model
from evaluate import evaluate_model
import joblib

def main():
    print("--- Poverty Prediction ML Pipeline ---")
    
    # 1. Load Data
    df = load_census_data()
    
    # 2. Preprocess
    X_train, X_test, y_train, y_test, feature_names, label_encoder, scaler = preprocess_data(df)
    
    # 3. Train Model
    model = train_model(X_train, y_train, scaler, feature_names)
    
    # 4. Evaluate
    evaluate_model(model, X_test, y_test, label_encoder, feature_names)
    
    print("\n--- Pipeline Completed Successfully ---")
    print("Model and visualizations are available in the 'models/' directory.")

if __name__ == "__main__":
    main()
