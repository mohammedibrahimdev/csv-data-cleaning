import pandas as pd
import logging 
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

    logging.info("Loading dataset: %s" , file_path)

    df = pd.read_csv(file_path)

    logging.info("Dataset loaded successfully. Total rows: %d" , len(df))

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
    logging.info("Total rows saved: %d" , len(df))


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
# 8. Main Program
# -------------------------------

if __name__ == "__main__":

    df = load_data("data/raw_data.csv")

    # Execute actual cleaning pipeline
    df = clean_data(df)

    # Validate cleaning decisions
    df = check_missing_customer_id(df)
    df = check_missing_description(df)
    df = check_negative_quantity(df)
    df = check_unit_price(df)
    df = check_country(df)

    print("Dataset shape:", df.shape)

    save_data(df, "data/cleaned_data.csv")

    verify_saved_data("data/cleaned_data.csv")