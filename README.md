# csv-data-cleaning
Scripts and sample datasets for cleaning, formatting, and deduplicating CSV, Excel
# CSV & Excel Data Cleaning Practice

Sample workflow for cleaning, formatting, and deduplicating messy CSV datasets using Python (`pandas`).

## What This Script Does
- Parses custom delimiters (`|`) and exports clean UTF-8 CSV files
- Removes duplicate rows
- Standardizes names (Title Case, extra spaces removed) and emails (lowercase, missing values handled)
- Converts mixed date formats into `YYYY-MM-DD`
- Cleans currency symbols and converts totals into numeric values
