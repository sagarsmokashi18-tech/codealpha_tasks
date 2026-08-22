import pandas as pd
import numpy as np
import matplotlib.pyplot as plt
import seaborn as sns
import os

def load_data(filepath):
    """Loads the dataset and returns a pandas DataFrame."""
    try:
        df = pd.read_csv(filepath)
        print(f"Successfully loaded dataset with {df.shape[0]} rows and {df.shape[1]} columns.")
        return df
    except Exception as e:
        print(f"Error loading data: {e}")
        return None

def clean_data(df):
    """Performs basic cleaning on the books dataset."""
    df = df.copy()
    
    # Check if 'price_gbp' is numeric, if it's a string like '£10.50', clean it
    if df['price_gbp'].dtype == 'O':
        df['price_gbp'] = df['price_gbp'].astype(str).str.replace(r'[^\d.]', '', regex=True).astype(float)
        
    # Convert rating to numeric if it's string-based (e.g., 'One', 'Two', etc.)
    rating_map = {'One': 1, 'Two': 2, 'Three': 3, 'Four': 4, 'Five': 5}
    if df['rating'].dtype == 'O' and df['rating'].isin(rating_map.keys()).any():
        df['rating_num'] = df['rating'].map(rating_map)
    else:
        df['rating_num'] = pd.to_numeric(df['rating'], errors='coerce')
        
    return df

def save_figure(fig, filename, output_dir="../outputs/figures"):
    """Saves a matplotlib figure to the specified directory."""
    if not os.path.exists(output_dir):
        os.makedirs(output_dir)
    filepath = os.path.join(output_dir, filename)
    fig.savefig(filepath, bbox_inches='tight', dpi=300)
    print(f"Figure saved to {filepath}")
    
def detect_outliers_iqr(df, column):
    """Detects outliers in a specific column using the IQR method."""
    Q1 = df[column].quantile(0.25)
    Q3 = df[column].quantile(0.75)
    IQR = Q3 - Q1
    lower_bound = Q1 - 1.5 * IQR
    upper_bound = Q3 + 1.5 * IQR
    
    outliers = df[(df[column] < lower_bound) | (df[column] > upper_bound)]
    return outliers, lower_bound, upper_bound
