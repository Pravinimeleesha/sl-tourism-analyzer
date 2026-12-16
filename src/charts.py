import os

import matplotlib.pyplot as plt
from matplotlib.ticker import StrMethodFormatter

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
    
    path = os.path.join(OUTPUT_FOLDER, f"monthly_trend_{years[0]}_{years[1]}.png")
    plt.savefig(path)   
    print(f"Saved {path}")
    
def plot_top_countries(dataset, n=10, year=None):
    """Horizontal bar chart of the top n source countries."""
    top_countries = dataset.top_countries(n=n, year=year)

    if year is not None:
        label = str(year)
    else:
        label = "2024-2025"

    plt.figure(figsize=(10, 5))
    plt.barh(top_countries.index, top_countries.values)
    plt.gca().invert_yaxis()
    plt.gca().xaxis.set_major_formatter(StrMethodFormatter("{x:,.0f}"))
    plt.title(f"Top {n} Countries by Tourist Arrivals to Sri Lanka ({label})")
    plt.xlabel("Arrivals")
    plt.ylabel("Countries")
    plt.tight_layout()

    path = os.path.join(OUTPUT_FOLDER, f"top_countries_{label}.png")
    plt.savefig(path)
    plt.close()
    print(f"Saved {path}")

def plot_country_trend(dataset, country):
    
    trend = dataset.country_trend(country)
    if trend.empty:
        return
    
    labels = [f"{y}-{m:02d}" for y, m in zip(trend["year"], trend["month"])]
    
    plt.figure(figsize=(12, 5))
    plt.plot(labels,trend["arrivals"], marker="o")
    plt.xticks(rotation=45)
    plt.gca().yaxis.set_major_formatter(StrMethodFormatter("{x:,.0f}"))
    plt.title(f"Monthly Tourist Arrivals from {country} (2024-2025)")
    plt.xlabel("Month")
    plt.ylabel("Arrivals")
    plt.grid(alpha=0.3)
    plt.tight_layout()
    
    filename = f"trend_{country.replace(' ','_')}.png"
    path = os.path.join(OUTPUT_FOLDER, filename)
    plt.savefig(path)
    plt.close()
    print(f"Saved {path}")
    
if __name__ == "__main__":
    os.makedirs(OUTPUT_FOLDER, exist_ok=True)
    data = TourismDataset(load_data())
    plot_monthly_trend(data)
    plot_top_countries(data, n=10, year=2025)
    plot_top_countries(data, n=10, year=2024)
    plot_country_trend(data, "India")
    plot_country_trend(data,"Russia")
    plot_country_trend(data,"Wakanda")