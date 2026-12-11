import pandas as pd
import logging
import json
from pathlib import Path

LOG_DIR = Path("logs")
LOG_DIR.mkdir(exist_ok=True)

logging.basicConfig(
    level=logging.INFO,
    format="%(asctime)s - %(levelname)s - %(message)s",

    handlers=[
        logging.FileHandler(LOG_DIR / "pipeline.log"),
        logging.StreamHandler()
    ]
)


# -------------------------------
# 1. Load Data
# -------------------------------

def load_data(file_path):

    logging.info("Loading dataset: %s", file_path)

    try:
        df = pd.read_csv(file_path)

    except FileNotFoundError:
        logging.error("Dataset file not found: %s" , file_path)
        raise

    except pd.errors.ParserError:
        logging.error("Unable to parse CSV file: %s" , file_path)
        raise
    
    logging.info("Dataset loaded successfully. Total rows: %d", len(df))

    return df


# -------------------------------
# 2. Remove Duplicates
# -------------------------------

def remove_duplicates(df):
    original_rows = len(df)

    df = df.drop_duplicates()

    removed_rows = original_rows - len(df)

    logging.info("Original rows: %d", original_rows)
    logging.info("Removed duplicates: %d", removed_rows)
    logging.info("Remaining rows: %d", len(df))

    return df


#-------------------------
# Adding new Column
#-------------------------

def add_cancellation_flag(df):
    df["is_cancelled"] = df["InvoiceNo"].str.startswith("C", na=False)

    return df


# -------------------------------
# 3. Convert InvoiceDate
# -------------------------------

def convert_invoice_date(df):

    logging.info("Starting InvoiceDate conversion")

    df["InvoiceDate"] = pd.to_datetime(
        df["InvoiceDate"],
        format="%Y-%m-%d %H:%M:%S",
        errors="coerce"
    )

    invalid_dates = df["InvoiceDate"].isna().sum()

    if invalid_dates > 0:
        logging.warning("%d InvoiceDate values could not be converted", invalid_dates)

    logging.info("InvoiceDate conversion completed")
    logging.info("Invalid dates after conversion: %d", invalid_dates)
    logging.info("InvoiceDate datatype: %s", df["InvoiceDate"].dtype)

    return df


# -------------------------------
# 4. Main Cleaning Function
# -------------------------------

def clean_data(df):

    df = remove_duplicates(df)

    df = convert_invoice_date(df)

    df = add_cancellation_flag(df)

    return df


# -------------------------------
# 5. Validation Functions
# -------------------------------

def check_missing_customer_id(df):
    missing_count = df["CustomerID"].isna().sum()

    print("Missing CustomerID records:", missing_count)

    return df


def check_missing_description(df):
    missing_count = df["Description"].isna().sum()

    print("Missing Description records:", missing_count)

    return df


def check_negative_quantity(df):
    negative_count = (df["Quantity"] < 0).sum()

    print("Negative Quantity records:", negative_count)

    return df


def check_unit_price(df):
    zero_price_count = (df["UnitPrice"] == 0).sum()
    negative_price_count = (df["UnitPrice"] < 0).sum()

    print("Zero UnitPrice records:", zero_price_count)
    print("Negative UnitPrice records:", negative_price_count)

    return df


def check_country(df):
    missing_country = df["Country"].isna().sum()
    unique_countries = df["Country"].nunique()

    print("Missing Country records:", missing_country)
    print("Unique countries:", unique_countries)

    return df


# -------------------------------
# 6. Save Data
# -------------------------------

def save_data(df, file_path):
    df.to_csv(file_path, index=False)

    logging.info("Cleaned dataset saved successfully: %s", file_path)
    logging.info("Total rows saved: %d", len(df))


# -------------------------------
# 7. Verify Saved Data
# -------------------------------

def verify_saved_data(file_path):
    saved_df = pd.read_csv(file_path)

    print("----- Saved Dataset Verification -----")
    print("Saved dataset shape:", saved_df.shape)
    print("Columns:", saved_df.columns.tolist())
    print("Missing CustomerID:", saved_df["CustomerID"].isna().sum())
    print("Missing Description:", saved_df["Description"].isna().sum())

    return saved_df


# -------------------------------
# 8. Generate Summary
# -------------------------------

def generate_summary(original_df, cleaned_df):

    original_rows = len(original_df)
    final_rows = len(cleaned_df)
    duplicates_removed = original_rows - final_rows

    missing_customer_id = int(cleaned_df["CustomerID"].isna().sum())

    missing_description = int(cleaned_df["Description"].isna().sum())

    negative_quantity = int((cleaned_df["Quantity"] < 0).sum())

    zero_unit_price = int((cleaned_df["UnitPrice"] == 0).sum())

    negative_unit_price = int((cleaned_df["UnitPrice"] < 0).sum())

    cancelled_invoices = int(cleaned_df["is_cancelled"].sum())

    summary = {
        "original_rows": original_rows,
        "final_rows": final_rows,
        "duplicates_removed": duplicates_removed,
        "missing_customer_id": missing_customer_id,
        "missing_description": missing_description,
        "negative_quantity": negative_quantity,
        "zero_unit_price": zero_unit_price,
        "negative_unit_price": negative_unit_price,
        "cancelled_invoices": cancelled_invoices
    }

    return summary


# -------------------------------
# 9. Save Summary
# -------------------------------

def save_summary(summary, file_path):

    with open(file_path, "w") as file:
        json.dump(summary, file, indent=4)

    logging.info("Summary report saved: %s", file_path)


# -------------------------------
# 10. Main Program
# -------------------------------

if __name__ == "__main__":

    original_df = load_data("data/raw_data.csv")

    # Execute actual cleaning pipeline
    df = clean_data(original_df)

    # Validate cleaning decisions
    df = check_missing_customer_id(df)
    df = check_missing_description(df)
    df = check_negative_quantity(df)
    df = check_unit_price(df)
    df = check_country(df)

    print("Dataset shape:", df.shape)

    save_data(df, "data/cleaned_data.csv")

    verify_saved_data("data/cleaned_data.csv")

    # Generate summary report
    summary = generate_summary(original_df, df)

    # Create reports directory
    Path("reports").mkdir(exist_ok=True)

    # Save summary report
    save_summary(summary, "reports/summary.json")