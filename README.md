# CSV Data Cleaning Pipeline

A Python and Pandas project that investigates and cleans the UCI Online Retail dataset (541,909 rows). Before cleaning anything, I investigated the unusual records and wrote down a rule, with evidence, for each data quality issue.

## Dataset

**UCI Online Retail:** https://archive.ics.uci.edu/dataset/352/online-retail

Transactions from a UK-based online retailer. Original size: 541,909 rows, 8 columns.

| Column | Description |
|---|---|
| InvoiceNo | Invoice number (starts with `C` for cancellations) |
| StockCode | Product code |
| Description | Product description |
| Quantity | Units purchased |
| InvoiceDate | Transaction date and time |
| UnitPrice | Price per unit |
| CustomerID | Customer number |
| Country | Customer's country |

## What the Pipeline Does

1. Loads the raw CSV, with error handling for missing files and CSV parsing errors.
2. Removes exact duplicate rows.
3. Converts `InvoiceDate` to a datetime type.
4. Adds an `is_cancelled` column for invoices starting with `C`.
5. Runs data quality checks (missing values, negative quantities, prices, and countries).
6. Saves the cleaned CSV and verifies the saved file.
7. Writes a JSON summary report.
8. Logs pipeline activities to the console and to `logs/pipeline.log`.

## Cleaning Decisions

I investigated each issue first, then decided what to do. The full evidence is in [docs/CLEANING_STRATEGY.md](docs/CLEANING_STRATEGY.md).

| Issue | Action | Reason |
|---|---|---|
| Duplicate rows | Removed | Exact copies add no information |
| Missing CustomerID | Kept | The rest of the transaction is still useful |
| Missing Description | Kept | Other columns are still useful |
| Negative Quantity | Kept | Cancellations, returns or stock adjustments |
| Zero UnitPrice | Kept | Not enough evidence that these rows are invalid |
| Negative UnitPrice | Kept | Both rows look like accounting adjustments |
| Cancelled invoices | Kept and flagged | Useful for analysis, so flagged in `is_cancelled` |
| InvoiceDate | Converted to datetime | Allows date filtering and sorting |
| Country | Kept | No missing values, 38 countries |

## Results

| Metric | Original | Cleaned |
|---|---:|---:|
| Rows | 541,909 | 536,641 |
| Columns | 8 | 9 |
| Duplicate rows removed | - | 5,268 |
| Missing CustomerID | 135,080 | 135,037 |
| Missing Description | 1,454 | 1,454 |
| Negative Quantity | 10,624 | 10,587 |
| Zero UnitPrice | 2,515 | 2,510 |
| Negative UnitPrice | 2 | 2 |
| Invalid InvoiceDate | 0 | 0 |
| Missing Country | 0 | 0 |
| Unique countries | 38 | 38 |

The extra column in the cleaned data is `is_cancelled`.

## Project Structure

```text
csv-data-cleaning/
├── data/
│   ├── raw_data.csv
│   └── cleaned_data.csv
├── docs/
│   └── CLEANING_STRATEGY.md
├── logs/
│   └── pipeline.log
├── reports/
│   └── summary.json
├── src/
│   ├── cleaner.py
│   └── investigation_dataset.py
├── tests/
│   ├── test_cleaner/
│   │   ├── test_add_cancellation_flag.py
│   │   ├── test_convert_invoice_date.py
│   │   ├── test_missing_customer_id.py
│   │   └── test_remove_duplicate.py
│   └── test_pipeline/
│       └── test_pipeline.py
├── .gitignore
├── README.md
└── requirements.txt
```

`src/investigation_dataset.py` is the script I used to investigate the raw data before writing the cleaning rules.

## Technologies

- Python
- Pandas
- NumPy
- Pytest
- Git and GitHub

## How to Run

1. Clone the repository

   ```bash
   git clone https://github.com/mohammedibrahimdev/csv-data-cleaning.git
   cd csv-data-cleaning
   ```

2. Install the libraries

   ```bash
   pip install -r requirements.txt
   ```

3. Download the dataset from the link above, convert the Excel file to CSV, and save it as `data/raw_data.csv`.

4. Run the pipeline from the project folder

   ```bash
   python -m src.cleaner
   ```

The pipeline creates `data/cleaned_data.csv`, `reports/summary.json`, and `logs/pipeline.log`.

## Testing

```bash
python -m pytest -v
```

- **Unit tests** use small sample DataFrames to test individual cleaning functions, including duplicate removal, date conversion, cancellation flag generation, and retention of records with missing CustomerID.
- **Integration tests** run the full pipeline on the real dataset and check the final shape, expected columns, data types, and data quality counts.
- The integration tests are skipped if `data/raw_data.csv` is not present.

## Summary Report

`reports/summary.json` is written every time the pipeline runs:

```json
{
    "original_rows": 541909,
    "final_rows": 536641,
    "duplicates_removed": 5268,
    "missing_customer_id": 135037,
    "missing_description": 1454,
    "negative_quantity": 10587,
    "zero_unit_price": 2510,
    "negative_unit_price": 2
    "cancelled_invoices": 9251
}
```

## What I Learned

- Investigating a real dataset with Pandas before deciding how to clean it.
- Writing down each cleaning rule with its evidence and reason.
- Writing small, reusable functions.
- Adding logging and error handling to a script.
- Writing unit and integration tests with Pytest, including fixtures.
- Generating a JSON report from the results.
- Organizing and publishing a project with Git and GitHub.