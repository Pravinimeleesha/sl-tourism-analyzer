import pandas as pd

def load_data(path="data/processed/arrivals.csv"):
    try:
        data = pd.read_csv(path)
        return data
    except FileNotFoundError :
        print(f"Error loading data from {path}. Run 'python - src.build_dataset.py' first.")
        return None
    except pd.errors.EmptyDataError:
        print(f"File is empty : {path}")
        return None

if __name__ == "__main__":
    data = load_data()
    if data is not None:
        print(data.head())
        print(data.shape)