import pandas as pd

def build_rfm(clean_df: pd.DataFrame, snapshot_date=None) -> pd.DataFrame:
    columns = ["CustomerID", "Recency", "Frequency", "Monetary", "R_Score", "F_Score", "M_Score", "RFM_Score", "Segment"]
    if clean_df.empty:
        return pd.DataFrame(columns=columns)
    snap = pd.Timestamp(snapshot_date) if snapshot_date else pd.Timestamp(clean_df["OrderDate"].max()) + pd.Timedelta(days=1)
    agg = clean_df.groupby("CustomerID").agg(LastPurchase=("OrderDate", "max"), Frequency=("OrderID", "nunique"), Monetary=("Revenue", "sum"))
    agg["Recency"] = (snap - agg["LastPurchase"]).dt.days
    agg["R_Score"] = pd.qcut(agg["Recency"].rank(method="first"), 5, labels=[5,4,3,2,1]).astype(int)
    agg["F_Score"] = pd.qcut(agg["Frequency"].rank(method="first"), 5, labels=[1,2,3,4,5]).astype(int)
    agg["M_Score"] = pd.qcut(agg["Monetary"].rank(method="first"), 5, labels=[1,2,3,4,5]).astype(int)
    agg["RFM_Score"] = agg[["R_Score","F_Score","M_Score"]].astype(str).agg("".join, axis=1)
    def segment(r):
        if r.R_Score >= 4 and r.F_Score >= 4 and r.M_Score >= 4: return "Champions"
        if r.R_Score >= 3 and r.F_Score >= 3: return "Loyal Customers"
        if r.R_Score >= 4 and r.F_Score <= 2: return "Potential Loyalists"
        if r.R_Score <= 2 and r.F_Score >= 3: return "At Risk"
        return "Hibernating / Lost"
    agg["Segment"] = agg.apply(segment, axis=1)
    return agg.reset_index().sort_values(["RFM_Score","Monetary"], ascending=False)
