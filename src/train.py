from sklearn.ensemble import RandomForestClassifier
import joblib
import os

def train_model(X_train, y_train, scaler, feature_names):
    """
    Trains a Random Forest model and saves all necessary artifacts.
    """
    print("Training Random Forest model...")
    model = RandomForestClassifier(n_estimators=100, random_state=42, n_jobs=-1)
    model.fit(X_train, y_train)
    
    # Save artifacts relative to the project root regardless of current working directory
    models_dir = os.path.join(os.path.dirname(os.path.dirname(os.path.abspath(__file__))), 'models')
    os.makedirs(models_dir, exist_ok=True)
    joblib.dump(model, os.path.join(models_dir, 'poverty_model.joblib'), compress=3)
    joblib.dump(scaler, os.path.join(models_dir, 'scaler.joblib'))
    joblib.dump(list(feature_names), os.path.join(models_dir, 'features_list.joblib'))
    
    print("Model and preprocessing artifacts saved to 'models/'.")
    return model

if __name__ == "__main__":
    # This would require preprocessed data to run independently
    pass
