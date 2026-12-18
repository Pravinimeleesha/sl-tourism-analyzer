🇱🇰 Sri Lanka Tourism Arrivals Analyzer

A Python data project that turns the Sri Lanka Tourism Development Authority's (SLTDA) monthly PDF reports into a clean, validated dataset and analyses international tourist arrivals by country and month (January 2024 – December 2025).

Built as the mini project for an Introduction to Programming (Python) course, BSc Computer Science, University of Colombo School of Computing (UCSC).

📊 Key insights
Arrivals grew 15.2%, from 2,007,363 in 2024 to 2,312,137 in 2025.
India is by far the largest market: 948,485 arrivals over the two years, more than the United Kingdom and Russia combined. Indian arrivals grew 27% in 2025.
The UK overtook Russia as the second-largest market in 2025 (212,277 vs 186,580). Russian arrivals fell by about 8%.
December is the busiest month and May the quietest in both years. Arrivals in December are close to double those in May.
Russian travel is highly seasonal: about 30,000 visitors a month in the November–March winter, falling below 5,000 a month from May to September.

Monthly tourist arrivals, 2024 vs 2025

Top 10 source countries, 2024–2025

Monthly arrivals from Russia

All totals in this project exclude the Others rows of the SLTDA tables (groups of small countries), which make up about 2% of arrivals. They are therefore slightly below the official SLTDA totals.

✨ What it does
Extracts data from PDFs. Reads 24 SLTDA monthly reports and pulls out the "International tourist arrivals by country of residence" table.
Cleans messy data. Repairs numbers the PDF splits apart (e.g. 8 0 3 → 803), names that break across lines, region rows mixed in with countries, and country names that change between reports.
Validates every report. Checks that the extracted countries add up to the report's own TOTAL, with debug tools to find exactly where a row went missing.
Builds one dataset. Saves 1,786 rows to data/processed/arrivals.csv in a year, month, country, arrivals format.
Analyses it. A TourismDataset class answers questions such as yearly totals, monthly totals, top countries, a country's trend and growth rate.
Visualises it. Saves Matplotlib charts to outputs/.
Reports it. Writes a plain-text summary to outputs/summary_report.txt.
Ties it together in a terminal menu app.
🚀 Getting started
bash
git clone https://github.com/Pravinimeleesha/sl-tourism-analyzer.git
cd sl-tourism-analyzer

python -m venv venv
venv\Scripts\activate          # Windows
# source venv/bin/activate     # macOS / Linux

pip install -r requirements.txt

The cleaned dataset (data/processed/arrivals.csv) is included, so you can run the app straight away:

bash
python app.py
===== Sri Lanka Tourism Analyzer =====
1. Yearly totals and growth
2. Monthly arrivals for a year
3. Top countries
4. Search a country
5. Create all charts
6. Export summary report
0. Exit
Choose an option:

You can also run each part on its own:

bash
python -m src.analysis    # print the main analysis results
python -m src.charts      # save all charts to outputs/
python -m src.report      # save outputs/summary_report.txt
🗂️ Project structure
sl-tourism-analyzer/
├── app.py                    # terminal menu app
├── data/
│   ├── raw/                  # SLTDA PDF reports (not in the repo)
│   ├── manual_fixes.csv      # values checked by hand (see notes)
│   └── processed/
│       └── arrivals.csv      # final cleaned dataset
├── outputs/                  # charts (PNG) and summary report (TXT)
├── src/
│   ├── extract.py            # finds the country table in a PDF and reads its rows
│   ├── cleaner.py            # keeps real countries, fixes names, checks totals
│   ├── build_dataset.py      # runs all 24 reports and writes arrivals.csv
│   ├── check_regions.py      # debug tool: compares each region with its countries
│   ├── debug_lines.py        # debug tool: shows table lines that could not be read
│   ├── loader.py             # loads arrivals.csv with Pandas
│   ├── analysis.py           # TourismDataset class
│   ├── charts.py             # Matplotlib charts
│   └── report.py             # writes the text summary report
├── tests/
├── requirements.txt
└── README.md
🧹 How the data pipeline works
24 SLTDA PDFs  →  extract.py  →  cleaner.py  →  build_dataset.py  →  arrivals.csv
Find the table. Each report is scanned page by page for the page that contains "country of residence", "By Air" and "Canada". The page number differs between reports, so it is never hard-coded.
Read each line with a regular expression. A line like Canada 4,025 101 4,126 3,681 12.09 becomes the name Canada and the numbers after it.
Repair split numbers with a rule. For every row, By Air + By Sea = Total. The parser tries different ways of joining the number pieces until that rule holds, which turns 9,763 8 0 3 10,566 back into 9,763 + 803 = 10,566.
Recover names on neighbouring lines. When a row has numbers but no name (e.g. Germany printed on the next line, or United States 3,539 41,218 on the line before), the name is taken from the neighbouring line.
Keep only real countries. Region subtotals (EUROPE, South Asia …) and Others rows are removed using a list of known countries. Names are compared without spaces or capitals, so Mex ico still matches Mexico.
Validate. The sum of all countries plus Others must equal the report's TOTAL. Any report that does not match is flagged.
Apply manual fixes. Values that cannot be read from a PDF are added from data/manual_fixes.csv, with a note explaining each one.
Rebuilding the dataset from the PDFs

The raw PDFs are not included because of their size. To rebuild arrivals.csv:

Download the monthly reports for January 2024 – December 2025 from the SLTDA website (Statistics section).
Rename each file to YYYY_MM.pdf (for example 2024_01.pdf).
Put them in data/raw/ and run:
bash
python -m src.build_dataset
Processing 2024-01... Total check OK: 208253
Processing 2024-02... Total check OK: 218350
...
Manual fix: 2025-07 Hungary = 265

Saved 1786 rows to data/processed/arrivals.csv

Debug a single report:

bash
python -m src.check_regions data/raw/2024_11.pdf   # which region is missing data?
python -m src.debug_lines data/raw/2024_11.pdf     # which lines could not be read?
📝 Notes about the data
Arrivals means total tourist arrivals (by air + by sea) for that month, by country of residence.
Others rows are removed. They group several small countries together and cannot be treated as one country.
November 2024: SLTDA reported China and Taiwan together as "China (add Taiwan)", so the China figure for that month includes Taiwan.
December 2024: the Northern Europe Others row (1,134) is garbled in the PDF, so the total check shows a warning for this month. Country figures are not affected because Others rows are removed from the dataset.
July 2025: Hungary's row (265) could not be read from the PDF and was added manually from the report (see data/manual_fixes.csv).
United Arab Emirates appears in the PDFs as Emirates, United Arab or a broken name, and is standardised to United Arab Emirates.
Region names change between reports (e.g. Northern Europe / Norther Europe), which is why the cleaner uses a list of countries rather than a list of regions.
🎓 Python topics covered
Topic	Where
Variables, data types, strings	Number parsing and formatting throughout
Conditionals and loops	app.py menu, extraction loops
Functions and modules	Every file in src/, run with python -m
Lists, tuples, sets, dictionaries	COUNTRIES set, NAME_FIXES dictionary, list comprehensions
String manipulation and file handling	Regex parsing, csv module, report.py
Exception handling	loader.py, split_numbers(), input validation in app.py, report.py
Object-oriented programming	TourismDataset class in analysis.py
NumPy / Pandas / Matplotlib	analysis.py, charts.py
🔭 Planned
[ ] SQLite database and SQL queries
[ ] Interactive Streamlit dashboard
[ ] Simple arrivals forecast
[ ] Unit tests with pytest
🛠️ Built with
Python 3
pdfplumber: reading text from PDF reports
re (regular expressions): parsing table lines
csv, glob, os: file handling
Pandas: analysis
Matplotlib: charts
👩‍💻 Author

Pravini Meleesha Wasuki BSc Computer Science undergraduate, University of Colombo School of Computing (UCSC) GitHub: @Pravinimeleesha