import os 

from src.analysis import TourismDataset
from src.loader import load_data
from src.charts import MONTH_NAMES, OUTPUT_FOLDER

def build_report_lines(dataset):
    lines = []
    lines.append("=" * 50)
    lines.append(" SRI LANKA TOURISM ARRIVALS - SUMMARY REPORT")
    lines.append("Data: SLTDA monthly reports, Jan 2024 - Dec 2025")
    lines.append("=" * 50)
    lines.append("")
    
    lines.append("YEARLY TOTALS")
    for year, total in dataset.yearly_totals().items():
        lines.append(f"{year}:{total:,}")
    lines.append(f" Growth: +{dataset.growth_rate(2024,2025)}%")
    lines.append("")
   
    for year in (2024, 2025):   
        monthly= dataset.monthly_totals(year)
        busiest = monthly.idxmax()
        quietest = monthly.idxmin()
        lines.append(f"BUSIEST MONTH({year}): {MONTH_NAMES[busiest-1]}({monthly.max():,})")
        lines.append(f"QUIETEST MONTH({year}): {MONTH_NAMES[quietest-1]}({monthly.min():,})")
        lines.append("")
        
        lines.append("TOP 5 COUNTRIES ({year})")
        top = dataset.top_countries(year=year, n=5)
        for rank, (country, total) in enumerate(top.items(), start=1):
            lines.append(f"{rank}. {country:<18}: {total:>8,}")
        lines.append("")
        
    lines.append('Note: totals exclude "others" rows(about 2% of arrivals).')
    return lines

def save_report(dataset , filename="summery_report.txt"):
    os.makedirs(OUTPUT_FOLDER, exist_ok=True)
    path = os.path.join(OUTPUT_FOLDER, filename)
    try:
        with open(path, "w", encoding="utf-8") as f:
            f.write("\n".join(build_report_lines(dataset)))
            print(f"Report saved to {path}")
    except OSError as error:
        print(f"Error saving report: {error}")

if __name__ == "__main__":
    save_report(TourismDataset(load_data()))