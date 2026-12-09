import pandas as pd

from src.cleaner import convert_invoice_date


def test_convert_invoice_date():
    df = pd.DataFrame({
        "InvoiceDate": [
            "2010-12-01 08:26:00",
            "2010-12-01 08:28:00",
            "2010-12-01 08:30:00"
        ]
    })

    result = convert_invoice_date(df)

    assert pd.api.types.is_datetime64_any_dtype(
        result["InvoiceDate"]
    )

    assert result["InvoiceDate"].isna().sum() == 0