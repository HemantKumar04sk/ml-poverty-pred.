from sklearn.datasets import fetch_openml
import pandas as pd
import os

def load_census_data():
    """
    Fetches the Adult Census Income dataset from OpenML.
    OpenML ID: 1590
    """
    print("Fetching census data from OpenML...")
    data = fetch_openml(data_id=1590, as_frame=True, parser='auto')
    df = data.frame
    
    # Save raw data for persistence
    if not os.path.exists('data'):
        os.makedirs('data')
    df.to_csv('data/raw_census_data.csv', index=False)
    print(f"Data loaded successfully. Shape: {df.shape}")
    return df

if __name__ == "__main__":
    df = load_census_data()
    print(df.head())
