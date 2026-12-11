# Python CSV & Excel Cleaner

A clean Python utility script to clean, deduplicate, filter, and export CSV and Excel (`.xlsx`) files.

## Features
- Loads `.csv` and `.xlsx` files
- Normalizes column names and trims extra whitespace
- Removes empty rows and exact duplicate records
- Exports cleaned results to `.csv` or `.xlsx`

## Usage
```bash
pip install pandas openpyxl
python cleaner.py --input sample_dirty.csv --output cleaned_output.xlsx
