# RFM Customer Segmentation

Academic demonstration of Recency, Frequency and Monetary analysis using Python, pandas and Streamlit.

> **Data honesty:** the downloadable local package contains a synthetic demo dataset. It is not an HCLTech client dataset or real customer data. Metrics are illustrative only.

## Features
- CSV validation and cleaning; cancelled and invalid transactions excluded
- Customer-level RFM aggregation and quintile scoring
- Rule-based segments: Champions, Loyal Customers, Potential Loyalists, At Risk, Hibernating / Lost
- Streamlit dashboard, CSV export, SQLite example and unit tests

## Run
```bash
python -m venv .venv
# Windows: .venv\Scripts\activate
pip install -r requirements.txt
python run_pipeline.py
streamlit run app/streamlit_app.py
python -m unittest discover -s tests -v
```

Input columns: `OrderID, CustomerID, OrderDate, Quantity, UnitPrice, Status`.

Recency is days since last purchase (lower is better); Frequency is distinct completed orders; Monetary is sum of quantity × unit price. Snapshot defaults to one day after the latest transaction.

See `docs/PROJECT_NOTES.md` for scope and submission caveats.
