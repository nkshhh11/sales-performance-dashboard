# Sales Performance Dashboard

HCL Tech project submission. See the complete project structure, Python pipeline, SQL analytics, Jupyter notebook, Streamlit dashboard, Power BI preparation, documentation, and tests in this repository.

> Reproducible synthetic retail dataset (seed=42); not production customer data.

## Run
```bash
pip install -r requirements.txt
python src/01_generate_data.py
python src/02_clean_data.py
python src/build_data_dictionary.py
python src/03_load_sql.py
python src/04_analysis_charts.py
python -m pytest tests/test_pipeline.py -v
python -m streamlit run app/streamlit_app.py
```

HCL submission artefacts: `notebooks/HCL_Sales_Performance_Analysis.ipynb`, `docs/HCL_Sales_Performance_Dashboard_SRS.docx`, and `presentation/HCL_Sales_Performance_Dashboard.pptx`.

Large generated exports and the SQLite database are excluded from Git; generate them using the pipeline. Power BI native `.pbix` must be created using Power BI Desktop from the included exports, DAX and setup guide.
