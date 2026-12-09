import pandas as pd

from src.cleaner import add_cancellation_flag


def test_add_cancellation_flag():
    df = pd.DataFrame({
        "InvoiceNo": ["536365", "C536379", "536370", "C536380"]
    })

    result = add_cancellation_flag(df)

    assert result["is_cancelled"].tolist() == [
        False, True, False, True
    ]

    assert len(result) == len(df)