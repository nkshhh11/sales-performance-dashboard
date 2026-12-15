from pathlib import Path
import pandas as pd

def load_transactions(path: str | Path) -> pd.DataFrame:
    df = pd.read_csv(path, parse_dates=["OrderDate"])
    required = {"OrderID", "CustomerID", "OrderDate", "Quantity", "UnitPrice", "Status"}
    missing = required - set(df.columns)
    if missing:
        raise ValueError(f"Missing required columns: {sorted(missing)}")
    return df
