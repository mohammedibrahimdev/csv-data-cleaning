import pandas as pd

from src.cleaner import remove_duplicates, clean_data


# Sample data for preservation tests
def create_sample_data():

    df = pd.DataFrame({
        "InvoiceNo": ["1001", "1002", "1003", "1004"],
        "StockCode": ["A", "B", "C", "D"],
        "Description": ["Product A", None, "Product C", "Product D"],
        "Quantity": [5, -2, 10, -3],
        "InvoiceDate": [
            "2010-12-01 08:26:00",
            "2010-12-01 08:28:00",
            "2010-12-01 08:30:00",
            "2010-12-01 08:32:00"
        ],
        "UnitPrice": [10, 0, -5, 20],
        "CustomerID": [12345, None, 67890, None],
        "Country": [
            "United Kingdom",
            "France",
            "Germany",
            "France"
        ]
    })

    return df


# Test 1: Duplicate removal

def test_remove_duplicates():

    df = pd.DataFrame({
        "InvoiceNo": ["1001", "1002", "1001"],
        "StockCode": ["A", "B", "A"],
        "Quantity": [2, 3, 2]
    })

    result = remove_duplicates(df)

    assert len(result) == 2


# Test 2: Missing CustomerID preservation

def test_missing_customer_id_preserved():

    df = create_sample_data()

    result = clean_data(df)

    assert result["CustomerID"].isna().sum() == 2


# Test 3: Missing Description preservation

def test_missing_description_preserved():

    df = create_sample_data()

    result = clean_data(df)

    assert result["Description"].isna().sum() == 1


# Test 4: Negative Quantity preservation

def test_negative_quantity_preserved():

    df = create_sample_data()

    result = clean_data(df)

    assert (result["Quantity"] < 0).sum() == 2


# Test 5: Zero UnitPrice preservation

def test_zero_unit_price_preserved():

    df = create_sample_data()

    result = clean_data(df)

    assert (result["UnitPrice"] == 0).sum() == 1


# Test 6: Negative UnitPrice preservation

def test_negative_unit_price_preserved():

    df = create_sample_data()

    result = clean_data(df)

    assert (result["UnitPrice"] < 0).sum() == 1


# Test 7: Country preservation

def test_country_preserved():

    df = create_sample_data()

    result = clean_data(df)

    assert result["Country"].nunique() == 3
    assert result["Country"].isna().sum() == 0