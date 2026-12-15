import pandas as pd

def clean_transactions(df: pd.DataFrame) -> pd.DataFrame:
    out = df.copy()
    out["OrderDate"] = pd.to_datetime(out["OrderDate"], errors="coerce")
    out["Quantity"] = pd.to_numeric(out["Quantity"], errors="coerce")
    out["UnitPrice"] = pd.to_numeric(out["UnitPrice"], errors="coerce")
    out["CustomerID"] = out["CustomerID"].astype("string").str.strip()
    out["Status"] = out["Status"].astype("string").str.strip().str.title()
    out = out.dropna(subset=["OrderID", "CustomerID", "OrderDate", "Quantity", "UnitPrice"])
    out = out[(out["Quantity"] > 0) & (out["UnitPrice"] > 0) & out["Status"].ne("Cancelled")]
    out["Revenue"] = out["Quantity"] * out["UnitPrice"]
    return out.reset_index(drop=True)
