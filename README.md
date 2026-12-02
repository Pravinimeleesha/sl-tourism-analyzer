# 🇱🇰 Sri Lanka Tourism Arrivals Analyzer

A Python data project that turns the Sri Lanka Tourism Development Authority's (SLTDA) monthly PDF reports into a clean dataset and analyses international tourist arrivals by country and month (January 2024 – December 2025).

> Built as the mini project for Certificate Course in Basic Python Programming, University of Colombo.

---

## ✨ What it does

- **Extracts data from PDFs.** Reads 24 SLTDA monthly reports and pulls out the *"International tourist arrivals by country of residence"* table.
- **Cleans messy data.** Fixes numbers that the PDF splits apart (e.g. `8 0 3` → `803`), names that break across lines, region rows mixed in with countries, and inconsistent country names between reports.
- **Validates every report.** Checks that the extracted countries add up to the report's own `TOTAL`, and can compare each region against the countries under it to find exactly where a row went missing.
- **Builds one dataset.** Saves everything as `data/processed/arrivals.csv` in a tidy `year, month, country, arrivals` format.

### Planned
- [ ] `TourismDataset` class with analysis methods (top markets, monthly trends, year-on-year growth)
- [ ] Charts with Matplotlib (monthly trend, top 10 countries, seasonality)
- [ ] SQLite database and SQL queries
- [ ] Interactive Streamlit dashboard
- [ ] Simple arrivals forecast
- [ ] Unit tests with pytest

---

## 📊 Data source

All data comes from the **Monthly Tourist Arrivals Reports** published by the [Sri Lanka Tourism Development Authority](https://www.sltda.gov.lk) (Research & International Relations Division), based on Department of Immigration & Emigration figures.

The raw PDFs are **not included** in this repository because of their size. To rebuild the dataset:

1. Download the monthly reports for January 2024 – December 2025 from the SLTDA website (Statistics section).
2. Rename each file to `YYYY_MM.pdf` (for example `2024_01.pdf`, `2025_12.pdf`).
3. Put them in `data/raw/`.

---

## 🗂️ Project structure

```
sl-tourism-analyzer/
├── data/
│   ├── raw/                  # SLTDA PDF reports (not in the repo)
│   └── processed/
│       └── arrivals.csv      # final cleaned dataset
├── src/
│   ├── extract.py            # finds the country table in a PDF and reads its rows
│   ├── cleaner.py            # keeps real countries, fixes names, checks totals
│   ├── build_dataset.py      # runs all 24 reports and writes arrivals.csv
│   ├── check_regions.py      # debug tool: compares each region with its countries
│   ├── debug_lines.py        # debug tool: shows table lines that could not be read
│   ├── loader.py
│   └── analysis.py
├── tests/
├── app.py                    # Streamlit dashboard (planned)
├── requirements.txt
└── README.md
```

---

## 🚀 Getting started

```bash
git clone https://github.com/Pravinimeleesha/sl-tourism-analyzer.git
cd sl-tourism-analyzer

python -m venv venv
venv\Scripts\activate          # Windows
# source venv/bin/activate     # macOS / Linux

pip install -r requirements.txt
```

### Build the dataset

```bash
python -m src.build_dataset
```

Example output:

```
Reading 2024-01 ... Total check OK: 208253
Reading 2024-02 ... Total check OK: 218350
...
Saved 1775 rows to data/processed/arrivals.csv
```

### Debug a single report

```bash
python -m src.check_regions data/raw/2024_11.pdf   # which region is missing data?
python -m src.debug_lines data/raw/2024_11.pdf     # which lines could not be read?
```

---

## 🧹 How the extraction works

1. **Find the table.** Each report is scanned page by page for the page that contains *"country of residence"*, *"By Air"* and *"Canada"*. The page number differs between reports, so it is never hard-coded.
2. **Read each line with a regular expression.** A line like `Canada 4,025 101 4,126 3,681 12.09` becomes the name `Canada` and the number s after it.
3. **Repair split numbers with a rule.** For every row, *By Air + By Sea = Total*. The parser tries different ways of joining the number pieces until that rule holds, which turns `9,763 8 0 3 10,566` back into `9,763 + 803 = 10,566`.
4. **Recover names on neighbouring lines.** When a row has numbers but no name (e.g. `Germany` printed on the next line), the name is taken from the line before or after.
5. **Keep only real countries.** Region subtotals (`EUROPE`, `South Asia` …) and `Others` rows are removed using a list of known countries. Names are compared without spaces or capitals, so `Mex ico` still matches `Mexico`.
6. **Validate.** The sum of all countries plus `Others` must equal the report's `TOTAL`. Any report that does not match is flagged.

---

## 📝 Notes about the data

- **Arrivals** means total tourist arrivals (by air + by sea) for that month, by **country of residence**.
- **`Others` rows are removed** from the dataset. They group several small countries together and cannot be treated as one country.
- **November 2024:** SLTDA reported China and Taiwan together as *"China (add Taiwan)"*. In that month, the China figure includes Taiwan.
- **United Arab Emirates** appears in the PDFs as `Emirates`, `United Arab` or a broken name, and is standardised to `United Arab Emirates`.
- Some region names change between reports (e.g. `Northern Europe` / `Norther Europe`, `Mediterranean` / `Southern/ Mediterranean`). This is why the cleaner uses a list of countries rather than a list of regions.
- A few reports still show a small difference between the country sum and the report total; these are being fixed one by one with the debug tools above.
- **December 2024:** the Northern Europe `Others` row (1,134) is garbled in the PDF, so the total check shows a warning for this month. Country figures are not affected because `Others` rows are removed from the dataset.

---

## 🛠️ Built with

- **Python 3**
- **pdfplumber**: reading text from PDF reports
- **re** (regular expressions): parsing table lines
- **csv**, **glob**, **os**: file handling
- **Pandas, NumPy, Matplotlib**: analysis and charts *(in progress)*

---

## 👩‍💻 Author

**Pravini Meleesha Wasuki**
BSc Computer Science undergraduate, University of Colombo School of Computing (UCSC)
GitHub: [@Pravinimeleesha](https://github.com/Pravinimeleesha)
