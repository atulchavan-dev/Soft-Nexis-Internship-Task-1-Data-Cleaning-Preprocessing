# Soft Nexis Internship — Task 1: Data Cleaning & Preprocessing

This repository contains my solution for **Task 1: Data Cleaning & Preprocessing**, transforming raw, messy datasets into clean, analysis-ready CSV files using Python and `pandas`.

## Project Structure

- `organizations-100.csv` — Raw Organizations dataset (100 records)
- `clean_organizations.py` — Cleaning & validation script for Organizations
- `cleaned_organizations_100.csv` — Cleaned Organizations dataset (100 rows × 8 columns)
- `archive/Uncleaned_DS_jobs.csv` — Raw Data Science Job Postings dataset (672 records)
- `clean_ds_jobs.py` — Cleaning & validation script for DS Job Postings
- `cleaned_ds_jobs.csv` — Cleaned DS Job Postings dataset (659 rows × 16 columns)

## Cleaning Steps Applied

1. **Data Ingestion & Inspection:** Loaded raw CSVs and checked shape, data types, missing values, and duplicates.
2. **Deduplication & Column Management:** Removed duplicate rows, dropped redundant/high-missingness columns (`Index`, `index`, `Competitors`), and standardized column names to `snake_case`.
3. **Missing Value Handling:** Replaced `-1` placeholders with `NaN`, filled missing categorical fields with `"Unknown"`, and imputed missing numeric fields (`founded`, `rating`) with their medians.
4. **Data Type Correction & Format Standardization:** Stripped whitespace, normalized URLs to lowercase, removed trailing ratings from `company_name`, and parsed `salary_estimate` into numeric `min_salary_k`, `max_salary_k`, and `avg_salary_k`.
5. **Validation & Export:** Verified 0 missing values and 0 duplicate rows with `assert` checks before exporting the cleaned CSVs.

## How to Run

```bash
pip install pandas
python clean_organizations.py
python clean_ds_jobs.py
```
