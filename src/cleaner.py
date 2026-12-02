from src.extract import extract_country_rows

COUNTRIES = {
    "Canada", "Mexico", "United States", "Costa Rica", "Jamaica",
    "Argentina", "Brazil", "Chile", "Colombia",
    "Morocco", "Sudan", "Kenya", "Mauritius", "Nigeria", "South Africa",
    "China", "Japan", "South Korea", "Taiwan",
    "Cambodia", "Indonesia", "Malaysia", "Myanmar", "Philippines",
    "Singapore", "Thailand", "Vietnam",
    "Australia", "New Zealand",
    "Afghanistan", "Bangladesh", "Bhutan", "India", "Iran", "Maldives",
    "Nepal", "Pakistan",
    "Denmark", "Finland", "Norway", "Sweden", "United Kingdom",
    "Austria", "Belgium", "France", "Germany", "Netherlands", "Switzerland",
    "Belarus", "Czech Republic", "Estonia", "Hungary", "Kazakhstan",
    "Lithuania", "Poland", "Romania", "Russia", "Slovakia", "Ukraine",
    "Greece", "Italy", "Portugal", "Spain", "Turkey", "Israel",
    "Bahrain", "Egypt", "Iraq", "Jordan", "Kuwait", "Lebanon", "Oman",
    "Qatar", "Saudi Arabia", "United Arab Emirates",
}

NAME_FIXES = {
    "emirates": "United Arab Emirates",
    "unitedarab": "United Arab Emirates",
    "rab": "United Arab Emirates",
    "china(addtaiwan)": "Chaina",
    "europegreece": "Greece", 
}

def normalize(name):
    """Normalize a country name for comparison."""
    return name.replace(" ", "").lower()

COUNTRY_LOOKUP = {normalize(c) : c for c in COUNTRIES}

def clean_name(name):
    key = normalize(name)
    if key == "others":
        return "Others"
    if key in NAME_FIXES:
        return NAME_FIXES[key]
    return COUNTRY_LOOKUP.get(key)

def get_countries(rows):
    """Keep only real countries and check that the numbers add up to TOTAL."""
    report_total = None
    for name, total in rows:
        if name == "TOTAL":
            report_total = total
    
    country_rows = []
    for name, total in rows:
        proper = clean_name(name)
        if proper is not None:
            country_rows.append((proper,total))
    
    calculated = sum(total for name,total in country_rows)
    if calculated == report_total:
        print(f"Total check OK: {calculated} ")
    else:
        print(f"WARNING: countires add up to {calculated} but TOTAL is {report_total}" f"(missing {report_total - calculated})")
        
    return [(name,total) for name,total in country_rows if name != "Others"]   

if __name__ == "__main__":
    path = "data/raw/2024_01.pdf"
    rows = extract_country_rows(path)
    countries = get_countries(rows)
    for c in countries:
        print(c)
    print("Countries:" ,len(countries))