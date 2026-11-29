import re 
import sys

import pdfplumber

from src.extract import find_country_page, parse_line

def show_unparsed_lines(pdf_path):
    
    start = find_country_page(pdf_path)
    with pdfplumber.open(pdf_path) as pdf:
        for page in pdf.pages[start - 1:start+3]:
            for line in (page.extract_text() or "").split("\n"):
                if re.search(r"\d",line) and parse_line(line) is None:
                    print(line)
                    
if __name__ == "__main__":
    show_unparsed_lines(sys.argv[1])