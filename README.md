# Sales Performance Dashboard — HCL Tech Submission

**Repository:** https://github.com/nkshhh11/sales-performance-dashboard

An end-to-end retail and e-commerce analytics project covering synthetic data generation, data cleaning, data-quality audit, SQLite star-schema modelling, SQL analysis, Python EDA, KPI calculation, Streamlit dashboarding, Power BI preparation, Excel analysis and automated tests.

## HCL-specific deliverables
- Jupyter Notebook: `notebooks/HCL_Sales_Performance_Analysis.ipynb`
- Separate SRS: `docs/HCL_Sales_Performance_Dashboard_SRS.docx`
- PowerPoint: `presentation/HCL_Sales_Performance_Dashboard.pptx`
- HCL checklist: `HCL_SUBMISSION_CHECKLIST.md`

## Dataset disclosure
The project uses reproducible synthetic retail data generated with seed 42 over 2024-01-01 to 2025-12-31. It is not production or real customer data.

## Reported project results
- Revenue: $3,711,927.09
- Profit: $1,195,672.60 (32.21% margin)
- Valid orders: 5,728; active customers: 989
- Average order value: $648.03
- Order return rate: 12.55%
- YoY revenue growth: 18.16%
- 16 analytical SQL queries and 11/11 passing tests are recorded in the supplied project outputs.

## Run the project
```bash
pip install -r requirements.txt
python src/01_generate_data.py
python src/02_clean_data.py
python src/build_data_dictionary.py
python src/03_load_sql.py
python src/04_analysis_charts.py
python src/build_eda_notebook.py
python src/build_bi_excel_exports.py
python -m pytest tests/test_pipeline.py -v
python -m streamlit run app/streamlit_app.py
```

## Power BI
The project includes star-schema CSV exports, DAX measures and a Power BI Desktop setup guide. A native `.pbix` file is not in the supplied ZIP and must be assembled and saved using Power BI Desktop. Record a demo video separately if HCL requires one.

## Current publishing note
The repository has been initialized. The full source archive, notebook, SRS DOCX and presentation still need to be committed from the complete project ZIP. See `HCL_SUBMISSION_CHECKLIST.md`.
