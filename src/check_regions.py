import sys

from src.extract import extract_country_rows    
from src.cleaner import clean_name

def check_regions(pdf_path):
    """Compare every region row with the sum of the country rows under it"""
    rows = extract_country_rows(pdf_path)
    
    groups = []
    for name, total in rows:
        if name == "TOTAL":
            break
        if clean_name(name) is None:
            groups.append([name,total, 0])
        elif groups:
            groups[-1][2] += total
        
    for region, expected, got in groups:
        if got == 0:
            continue
        status = "OK" if got == expected else f"MISSING { expected - got}"
        print(f"{region:30} expected {expected:>7} got {got:>7} {status}")


if __name__ == "__main__":
    check_regions(sys.argv[1])