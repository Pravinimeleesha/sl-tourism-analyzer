import os 

from src.analysis import TourismDataset
from src.charts import (OUTPUT_FOLDER, plot_country_trend, plot_monthly_trend, plot_top_countries)
from src.charts import MONTH_NAMES
from src.loader import load_data
from src.report import save_report

def show_menu():
    print("\n==== Sri Lanka Tourism Analyzer ====")
    print("1. Yearly totals and growth")
    print("2. Monthly arrivals for a year")
    print("3. Top countries")
    print("4. Search a country")
    print("5. Create all charts")
    print("6. Export summary report")
    print("0. Exit")
    
def ask_year():
    """Ask the user for a year untill they type 2024 or 2025."""
    while True:
        try:
            year = int(input("Enter year (2024 or 2025): "))
            if year in (2024, 2025):
                return year
            print("Please enter 2024 or 2025.")
        except ValueError:
            print("That is not a number.Try again.")
            
def option_yearly(data):
    totals = data.yearly_totals()
    for year, total in totals.items():
        print(f"{year}: {total:,} ")
    print(f"Growth  2024 -> 2025: {data.growth_rate(2024, 2025):.2f}%")

def option_monthly(data):
    year = ask_year()
    totals = data.monthly_totals(year)
    print(f"\nMonthly arrivals in {year}")
    for month, total in totals.items():
        print(f"{MONTH_NAMES[month - 1]}: {total:>9,}")

def option_top_countries(data):
    """Show the top n source countries for one year or both years."""
    # TODO 1: n eka ahanna (Enter = 10, waradi number = 10)
    n_text = input("How many countries? (default 10): ").strip()
    if n_text == "":
        n = 10
    else:
        try:
            n = int(n_text)
        except ValueError:
            print("Not a number, showing 10.")
            n = 10

    year_text = input("Year (2024, 2025, or Enter for both): ").strip()
    if year_text == "":
        year = None
        label = "2024-2025"
    else:
        try:
            year = int(year_text)
            label = str(year)
        except ValueError:
            print("Not a valid year, showing both years.")
            year = None
            label = "2024-2025"

    top = data.top_countries(n=n, year=year)
    print(f"\nTop {n} source countries ({label})")
    for rank, (country, total) in enumerate(top.items(), start=1):
        print(f"{rank:2d}. {country:<20} {total:>10,}")
        

def option_search_country(data):
    country = input("Enter a country name: ").strip().title()
    trend = data.country_trend(country)
    if trend.empty:
        return
    
    print(f"\nMonthly arrivals from {country}")
    for year, month , arrivals in trend.itertuples(index=False):
        print(f"{MONTH_NAMES[month - 1]} {year}: {arrivals:>8,}")
    print(f"Total: {trend['arrivals'].sum():,}")
    
    plot_country_trend(data, country)
         
def option_charts(data):
    plot_monthly_trend(data)
    plot_top_countries(data)
    plot_country_trend(data, year=2025)
    plot_country_trend(data, "India")
    plot_country_trend(data,"Russia")
    print(f"All charts saved in the '{OUTPUT_FOLDER}' folder.")
    
def main():
    df = load_data()
    if df is None:
        return
    data = TourismDataset(df)
    os.makedirs(OUTPUT_FOLDER, exist_ok=True)
    
    while True:
        show_menu()
        choice = input("Choose an option: ").strip()
        
        if choice == "1":
            option_yearly(data)
        elif choice == "2":
            option_monthly(data)
        elif choice == "3":
            option_top_countries(data)
        elif choice == "4":
            option_search_country(data)
        elif choice == "5":
            option_charts(data)
        elif choice == "6":
            save_report(data)
        elif choice == "0":
            print("Exiting...")
            break
        else:
            print("Invalid choice. Please choose 0-5.")
            
if __name__ == "__main__":
    main()
        