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
    
    # Save artifacts
    if not os.path.exists('models'):
        os.makedirs('models')
    joblib.dump(model, 'models/poverty_model.joblib')
    joblib.dump(scaler, 'models/scaler.joblib')
    joblib.dump(list(feature_names), 'models/features_list.joblib')
    
    print("Model and preprocessing artifacts saved to 'models/'.")
    return model

if __name__ == "__main__":
    # This would require preprocessed data to run independently
    pass
