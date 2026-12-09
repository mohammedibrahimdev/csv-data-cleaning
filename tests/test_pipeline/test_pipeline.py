from pathlib import Path
import pandas as pd
import pytest

from src.cleaner import load_data , clean_data

RAW_DATA_PATH = Path("data/raw_data.csv")

@pytest.fixture(scope="module")
def cleaned_dataset():
    if not RAW_DATA_PATH.exists():
        pytest.skip("Raw dataset not found")

    raw_df = load_data(RAW_DATA_PATH)
    cleaned_df = clean_data(raw_df)

    return cleaned_df


def test_pipelines_shape(cleaned_dataset):
    assert cleaned_dataset.shape == (536641 , 9)


def test_no_duplicates(cleaned_dataset):
    assert cleaned_dataset.duplicated().sum() == 0


def test_invoice_date_datatype(cleaned_dataset):
    assert pd.api.types.is_datetime64_any_dtype(
        cleaned_dataset['InvoiceDate']
    )


def test_no_invalid_dates(cleaned_dataset):
    assert cleaned_dataset["InvoiceDate"].isna().sum() == 0


def test_missing_customer_id_preserved(cleaned_dataset):
    assert cleaned_dataset["CustomerID"].isna().sum() == 135037


def test_missing_description_preserved(cleaned_dataset):
    assert cleaned_dataset["Description"].isna().sum() == 1454


def test_negative_quantity_preserved(cleaned_dataset):
    assert (cleaned_dataset["Quantity"] < 0).sum() == 10587


def test_zero_unit_price_preserved(cleaned_dataset):
    assert (cleaned_dataset["UnitPrice"] == 0).sum() == 2510


def test_negative_unit_price_preserved(cleaned_dataset):
    assert (cleaned_dataset["UnitPrice"] < 0).sum() == 2



def test_country_preserved(cleaned_dataset):
    assert cleaned_dataset["Country"].nunique() == 38
    assert cleaned_dataset["Country"].isna().sum() == 0


def test_expected_columns(cleaned_dataset):
    expected_columns = [
        "InvoiceNo",
        "StockCode",
        "Description",
        "Quantity",
        "InvoiceDate",
        "UnitPrice",
        "CustomerID",
        "Country",
        "is_cancelled"
    ]

    assert cleaned_dataset.columns.tolist() == expected_columns
