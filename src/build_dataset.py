import csv
import glob
import os

from src.extract import extract_country_rows
from src.cleaner import get_countries

RAW_FOLDER = "data/raw"
OUTPUT_FILE = "data/processed/arrivals.csv"

def get_year_month(pdf_path):
    """'data/raw/2024_01.pdf'->(2024,1)"""
    filename = os.path.basename(pdf_path)
    name = filename.replace(".pdf","")
    year,month = name.split("_")
    return int(year), int(month)



def build_dataset():
    """Read every PDF in data/raw and return a list of [year, month, country,arrivals]."""
    all_raows= []
    pdf_files = sorted(glob.glob(os.path.join(RAW_FOLDER, "*.pdf")))
    
    for pdf_path in pdf_files:
        year,month = get_year_month(pdf_path)
        print(f"Processing {year}-{month:02d}...",end=" ")
        
        rows = extract_country_rows(pdf_path)
        countries = get_countries(rows)
        
        for country, arrivals in countries:
            all_raows.append([year, month, country, arrivals])
            
    return all_raows

def save_csv(rows, path):
    """Write rows to a CSV file with a header line"""
    with open(path, "w", newline="",encoding="utf-8") as f:
        writer = csv.writer(f)
        writer.writerow(["year","month","country","arrivals"])
        writer.writerows(rows)
        
if __name__ == "__main__":
    data = build_dataset()
    save_csv(data, OUTPUT_FILE)
    print(f"\nSaved {len(data)} rows to {OUTPUT_FILE}")