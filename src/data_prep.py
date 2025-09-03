import pandas as pd

def load_dataset(path='data/sample_customers.csv'):
    return pd.read_csv(path)
