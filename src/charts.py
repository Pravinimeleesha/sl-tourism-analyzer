import os

import matplotlib.pyplot as plt

from src.analysis import TourismDataset
from src.loader import load_data

OUTPUT_FOLDER = "outputs"
MONTH_NAMES = ["Jan", "Feb", "Mar" , "Apr" , "May" , "Jun","Jul" , "Aug" , "Sep", "Oct","Nov","Dec"]

def plot_monthly_trend(dataset, years=(2024,2025)):
    plt.figure(figsize=(10,5))
    
    for year in years:
        totals = dataset.monthly_totals(year)
        plt.plot(MONTH_NAMES, totals.values, marker="o", label=str(year))
        
    plt.title("Monthly Tourist Arrivals to Sri Lanka")
    plt.xlabel("Month")
    plt.ylabel("Arrivals")
    plt.legend()
    plt.grid(alpha=0.3)
    plt.tight_layout()
    
    path = os.path.join(OUTPUT_FOLDER, "monthly_trend.png")
    plt.savefig(path)   
    print(f"Saved {path}")
    
if __name__ == "__main__":
    os.makedirs(OUTPUT_FOLDER, exist_ok=True)
    data = TourismDataset(load_data())
    plot_monthly_trend(data)