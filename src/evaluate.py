from sklearn.metrics import classification_report, confusion_matrix, accuracy_score
import matplotlib.pyplot as plt
import seaborn as sns
import pandas as pd
import joblib

def evaluate_model(model, X_test, y_test, le, feature_names):
    """
    Evaluates the model and prints performance metrics.
    """
    print("Evaluating model...")
    y_pred = model.predict(X_test)
    
    # Print Metrics
    print("\nModel Accuracy:", accuracy_score(y_test, y_pred))
    print("\nClassification Report:")
    print(classification_report(y_test, y_pred, target_names=le.classes_))
    
    # Confusion Matrix
    cm = confusion_matrix(y_test, y_pred)
    plt.figure(figsize=(8, 6))
    sns.heatmap(cm, annot=True, fmt='d', cmap='Blues', xticklabels=le.classes_, yticklabels=le.classes_)
    plt.title('Confusion Matrix')
    plt.ylabel('Actual')
    plt.xlabel('Predicted')
    plt.savefig('models/confusion_matrix.png')
    print("Confusion matrix saved to 'models/confusion_matrix.png'.")
    
    # Feature Importance
    importances = model.feature_importances_
    feat_importances = pd.Series(importances, index=feature_names)
    plt.figure(figsize=(10, 8))
    feat_importances.nlargest(10).plot(kind='barh')
    plt.title('Top 10 Feature Importances')
    plt.tight_layout()
    plt.savefig('models/feature_importance.png')
    print("Feature importance chart saved to 'models/feature_importance.png'.")

if __name__ == "__main__":
    pass
