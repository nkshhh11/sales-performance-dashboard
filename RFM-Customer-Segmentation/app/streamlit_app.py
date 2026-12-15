from pathlib import Path
import sys
import pandas as pd
import streamlit as st
ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "src"))
from data_loader import load_transactions
from cleaning import clean_transactions
from rfm import build_rfm
st.set_page_config(page_title="RFM Customer Segmentation", layout="wide")
st.title("RFM Customer Segmentation Dashboard")
st.caption("Academic demo using synthetic transaction data.")
uploaded = st.file_uploader("Upload CSV: OrderID, CustomerID, OrderDate, Quantity, UnitPrice, Status", type=["csv"])
raw = pd.read_csv(uploaded, parse_dates=["OrderDate"]) if uploaded else load_transactions(ROOT / "data/raw/demo_transactions.csv")
clean = clean_transactions(raw)
rfm = build_rfm(clean)
a,b,c = st.columns(3)
a.metric("Customers", f"{len(rfm):,}")
b.metric("Valid transactions", f"{len(clean):,}")
c.metric("Revenue", f"{clean.Revenue.sum():,.2f}")
st.subheader("Customer segments")
st.bar_chart(rfm["Segment"].value_counts())
st.subheader("RFM table")
st.dataframe(rfm, use_container_width=True)
st.download_button("Download RFM CSV", rfm.to_csv(index=False), "customer_rfm.csv", "text/csv")
