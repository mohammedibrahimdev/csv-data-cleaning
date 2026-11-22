# CSV Data Cleaning with Python and Pandas

A data cleaning project that analyzes a raw retail dataset, identifies data quality issues, and progressively transforms messy data into a clean, analysis-ready dataset using Python and Pandas.

> 🚧 **Status:** In Progress — Data Quality Analysis

## Dataset

**Online Retail Dataset**

- Source: UCI Machine Learning Repository
- Format: CSV
- Original dataset: Excel
- Records: 541,909
- Columns: 8

The dataset contains retail transaction records, including invoice numbers, product codes, quantities, prices, customer IDs, and countries.

The raw dataset is stored locally and is not included in this repository.

## Current Progress

### 1. Data Loading and Initial Inspection
- [x] Load the CSV dataset using Pandas.
- [x] Inspect dataset dimensions.
- [x] Examine column names and data types.
- [x] Analyze missing values.
- [x] Identify duplicate records.

### 2. Data Type Analysis
- [x] Convert `InvoiceDate` into datetime format.
- [x] Check for invalid dates.
- [x] Extract Year and Month from InvoiceDate.

### 3. Data Quality Investigation
- [x] Identify negative quantities.
- [x] Identify negative unit prices.
- [x] Investigate cancelled invoices.
- [x] Separate negative quantities from non-cancelled invoices.
- [x] Analyze missing values in unusual transaction records.
- [x] Investigate zero-priced transactions.
- [x] Analyze frequently occurring StockCodes in unusual records.
- [ ] Investigate StockCodes ending with special characters.

## Upcoming Tasks

- [ ] Decide how to handle duplicate records.
- [ ] Handle missing values appropriately.
- [ ] Investigate unusual transactions further.
- [ ] Standardize text columns.
- [ ] Implement data validation rules.
- [ ] Save the cleaned dataset.
- [ ] Build a reusable cleaning pipeline.
- [ ] Add logging and error handling.
- [ ] Write tests for the cleaning functions.

## Project Structure

```text
csv-data-cleaning/
│
├── data/
│   ├── raw_data.csv
│   └── cleaned_data.csv
│
├── src/
│   ├── __init__.py
│   └── clean.py
│
├── tests/
│   └── test_cleaner.py
│
├── logs/
│
├── requirements.txt
├── .gitignore
└── README.md