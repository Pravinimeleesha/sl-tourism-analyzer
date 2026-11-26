from src.extract import extract_country_rows

REGIONS = {
    "AMERICAS", "North America", "Caribbean & Central America", "South America",
    "AFRICA", "North Africa", "Africa",
    "ASIA & PACIFIC", "North East Asia", "South East Asia", "Oceania", "South Asia",
    "EUROPE", "Northern Europe", "Western Europe", "Central/ Eastern Europe", "Mediterranean",
    "MIDDLE EAST",
    "TOTAL",
}

def get_countries(rows):
    """Remove region rows and check that the numbers add up ti TOTAL."""
    report_total = None
    for name, total in rows:
        if name == "TOTAL":
            report_total = total
    
    country_rows = []
    for name, total in rows:
        if name in REGIONS:
            continue
        country_rows.append((name,total))
    
    calculated = sum(total for name,total in country_rows)
    if calculated == report_total:
        print(f"Total check OK: {calculated} ")
    else:
        print(f"WARNING: countires add up to {calculated} but report TOTAL is {report_total}")
        
    return [(name,total) for name,total in country_rows if name != "Others"]   

if __name__ == "__main__":
    path = "data/raw/2024_01.pdf"
    rows = extract_country_rows(path)
    countries = get_countries(rows)
    for c in countries:
        print(c)
    print("Countries:" ,len(countries))