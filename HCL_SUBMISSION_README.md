# HCL Tech Submission — Sales Performance Dashboard

GitHub repository: https://github.com/nkshhh11/sales-performance-dashboard

The complete local submission ZIP includes the original project source, Jupyter Notebook, separate SRS DOCX, 15-slide PowerPoint, SQL scripts, SQLite database, reports, data dictionary, Power BI exports and Excel workbook.

## Key artefacts
- Notebook: notebooks/HCL_Sales_Performance_Analysis.ipynb
- SRS: docs/HCL_Sales_Performance_Dashboard_SRS.docx
- Presentation: presentation/HCL_Sales_Performance_Dashboard.pptx
- Checklist: HCL_SUBMISSION_CHECKLIST.md

## Run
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

Dataset is synthetic and reproducible using seed 42. Native Power BI PBIX and a demo video require separate manual work.
