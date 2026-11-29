import pdfplumber
import re

NAME_PATTERN = re.compile(r"^([A-Za-z][A-Za-z &'.\-()]*?)\s+(\d.*)$")
LEADING_NAME = re.compile(r"^([A-Za-z][A-Za-z &'.\-()]*?)\s+\d")

def to_int(s):
    """'10,566' -> 10566"""
    return int(s.replace(',', ''))

def split_numbers(tokens):
    """Find air,sea,total where air + sea == total (fixes '8 0 3')."""
    for a in range(1,4):
        for s in range(1,4):
            for t in range(1,4):
                if a+s+t > len(tokens):
                    continue
                air="".join(tokens[:a])
                sea="".join(tokens[a:a+s])
                total="".join(tokens[a+s:a+s+t])
                try:
                    if to_int(air) + to_int(sea) == to_int(total):
                        return to_int(air), to_int(sea), to_int(total)
                except ValueError:
                    continue
    return None

def get_total(numbers_part):
    
    tokens = re.findall(r"[\d,]+", numbers_part)
    result = split_numbers(tokens)
    if result is None:
        return None
    return result[2] 

def parse_line(line):
    """Return (name,total) from one table line, or None."""
    match = NAME_PATTERN.match(line)
    if not match:
        return None
    name, numbers_part = match.groups()
    total= get_total(numbers_part)
    if total is None:
        return None
    return name.strip(), total

def has_digits(s):
    return bool(re.search(r"\d", s))

def find_country_page(pdf_path):
    with pdfplumber.open(pdf_path) as pdf:
        for i, page in enumerate(pdf.pages):
            text = page.extract_text()
            if text and "country of residence" in text.lower() and "By Air" in text and "Canada" in text:
                return i + 1
    return None

def extract_country_rows(pdf_path):
    """Read the country table across all its pages, returning a list of (name, total)."""
    start = find_country_page(pdf_path)
    if start is None:
        return []
    rows = []
    with pdfplumber.open(pdf_path) as pdf:
        for page in pdf.pages[start - 1:]:
            text = page.extract_text() or ""
            page_rows = []
            
            lines=text.split("\n")
            for i, line in enumerate(lines):
                row =parse_line(line)
                if row:
                    page_rows.append(row)
                elif re.match(r"^[\d]", line) and "%" not in line:
                    before = lines[i - 1] if i > 0 else ""
                    after = lines[i + 1] if i + 1 < len(lines) else ""
                    
                    
                    name_parts = []
                    if before and parse_line(before) is None:
                        match = LEADING_NAME.match(before)
                        if match:
                            name_parts = [match.group(1)]
                                    
                    if not name_parts:
                        name_parts = [p for p in (before, after) if p and not has_digits(p)]
                                                            
                    total = get_total(line)
                    if name_parts and total is not None:
                        page_rows.append((" ".join(name_parts).strip(), total))
                    
            if not page_rows:
                break
            rows.extend(page_rows)
    return rows

if __name__ == "__main__":
    path = "data/raw/2024_01.pdf"
    rows = extract_country_rows(path)
    for row in rows:
        print(row)
    print("Total rows:", len(rows))
        