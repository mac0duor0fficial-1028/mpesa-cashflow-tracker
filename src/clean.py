import pandas as pd


def clean_sales_data(df: pd.DataFrame) -> pd.DataFrame:
    """Clean raw sales records and remove invalid transaction amounts."""
    cleaned = df.copy()

    # Standardize column names
    cleaned.columns = [col.strip().lower().replace(" ", "_") for col in cleaned.columns]

    # Convert amount to numeric and drop rows with missing values
    cleaned["amount"] = pd.to_numeric(cleaned["amount"], errors="coerce")
    cleaned = cleaned.dropna(subset=["amount"])

    # Filter out negative transaction amounts
    cleaned = cleaned[cleaned["amount"] >= 0]

    return cleaned.reset_index(drop=True)

