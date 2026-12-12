# Software Requirements Specification (SRS)
## Sales Performance Dashboard
**HCL Tech Project Submission | Version 1.0 | 12 December 2026**

**GitHub repository:** https://github.com/nkshhh11/sales-performance-dashboard

## 1. Introduction
This SRS defines the functional, non-functional, data, interface and acceptance requirements for an end-to-end retail/e-commerce analytics platform. The system converts synthetic transactional CSV records into validated datasets, a SQLite star-schema database, analytical SQL outputs, Python EDA, KPI calculations and interactive dashboards.

### 1.1 Purpose
Specify the requirements and deliverables so the solution can be implemented, tested, demonstrated and evaluated consistently.

### 1.2 Scope
The scope includes reproducible dataset generation, data profiling and cleaning, quarantine and audit logging, data dictionary, relational star schema, SQL analysis, Jupyter Notebook EDA, KPI engine, Streamlit dashboard, Power BI preparation, Excel analysis, automated tests and documentation.

## 2. Overall Description
The intended users are business viewers, data analysts and project maintainers. The reported implementation uses Python, Pandas, NumPy, Matplotlib, Seaborn, SQLite/SQL, Streamlit, Plotly, Jupyter, Power BI, Excel and pytest. The development environment is VS Code with Python 3.14 as reported in the project README.

## 3. Functional Requirements
- **FR-01 Data generation:** generate at least 10,000 order-line records, 1,000 customers, 100 products, 10 categories, 5–8 regions and at least 24 months of transactions using fixed seed 42.
- **FR-02 Data quality:** identify missing values, duplicates, mixed formats, invalid ranges and referential-integrity errors.
- **FR-03 Cleaning:** standardize values, validate records and recalculate sales/profit while preserving raw files and logging each action.
- **FR-04 Quarantine:** retain unrecoverable records separately; never silently drop them.
- **FR-05 Data model:** create fact_sales and fact_returns with dim_date, dim_product, dim_customer, dim_region and dim_promotion.
- **FR-06 SQL analysis:** execute at least 15 analytical queries using JOIN, GROUP BY, CASE, CTEs, subqueries, views and window functions; export results as CSV.
- **FR-07 Python EDA:** provide an executable .ipynb notebook covering dataset overview, missing values, duplicates, descriptive statistics, product/customer/region/discount/return analysis and visualizations.
- **FR-08 KPIs:** calculate revenue, profit, orders, customers, AOV, margin, return rate, average discount, revenue growth and top product from validated data.
- **FR-09 Dashboard:** provide interactive filters for date, region, category, product, customer segment and order status; filters must update KPI cards, charts and tables.
- **FR-10 Reporting:** export KPI JSON, quality logs, SQL query results, figures and filtered CSV data.
- **FR-11 Testing:** validate primary/foreign keys, required fields, ranges, sales/profit calculations, Python-vs-SQL reconciliation and dashboard rendering.
- **FR-12 Documentation:** supply README, synopsis, SRS, final report, data dictionary, SQL guide, Power BI guide, Excel guide and viva questions.

## 4. Non-Functional Requirements
- **NFR-01 Reproducibility:** fixed random seed.
- **NFR-02 Data integrity:** no duplicate primary keys or orphan foreign keys; Python and SQL totals reconcile within $0.01.
- **NFR-03 Auditability:** raw inputs remain unchanged; cleaning and quarantine decisions are recorded.
- **NFR-04 Usability:** clear chart titles, labels, units and filter names.
- **NFR-05 Maintainability:** modular source files, type hints/docstrings where appropriate and automated tests.
- **NFR-06 Portability:** local SQLite database; Oracle SQL equivalents documented.
- **NFR-07 Security:** no credentials, tokens or private personal data committed to GitHub.

## 5. Data Requirements and Business Rules
Source tables: orders, customers, products, regions, promotions and returns. Warehouse tables: fact_sales, fact_returns, dim_date, dim_product, dim_customer, dim_region and dim_promotion. Cancelled orders are excluded from valid sales KPIs. Net sales = quantity × unit price × (1 − discount percentage). Profit = net sales − quantity × cost price. Date foreign keys must map to dim_date.

**Dataset disclosure:** the repository uses deterministic synthetic retail data (seed 42) spanning 2024-01-01 to 2025-12-31. Results are illustrative and do not represent real customers or production transactions.

## 6. KPI Definitions
- Total Revenue = sum of valid net sales.
- Total Profit = sum of profit after cost.
- Total Orders = count of distinct valid order IDs.
- Total Customers = count of distinct purchasing customers.
- Average Order Value = Total Revenue / Total Orders.
- Profit Margin (%) = Total Profit / Total Revenue × 100.
- Return Rate (%) = returned orders / total orders × 100.
- Average Discount (%) = mean discount percentage.
- YoY Revenue Growth (%) = (current year revenue − previous year revenue) / previous year revenue × 100.

## 7. External Interfaces
- **Data:** CSV files in data/raw, data/clean and data/quarantine.
- **Database:** SQLite at database/sales_analytics.db; SQL scripts under sql/.
- **Notebook:** notebooks/HCL_Sales_Performance_Analysis.ipynb.
- **Dashboard:** app/streamlit_app.py, launched with `python -m streamlit run app/streamlit_app.py`.
- **Power BI:** CSV exports, DAX measures and Desktop setup guide under powerbi/.

## 8. Acceptance Criteria
1. At least 10,000 cleaned order lines are available; project reports 10,400 cleaned lines.
2. SQLite foreign-key check returns zero violations.
3. All 16 SQL query outputs are exported.
4. Jupyter notebook runs top-to-bottom in the target environment.
5. pytest report records 11/11 passing checks (must be rerun before evaluation).
6. Dashboard filters dynamically update displayed values and charts.
7. Power BI exports, DAX measures and setup instructions are present.
8. README, data dictionary, SRS, final report and presentation are available.

## 9. HCL Tech Deliverables (Excel right-side requirements)
1. Problem statement and KPI definitions.
2. ER diagram or star-schema diagram.
3. Python cleaning script and executed notebook.
4. Oracle SQL scripts (DDL, load, queries and views), with SQLite implementation and Oracle equivalents documented.
5. Power BI dashboard (.pbix) with slicers and drill-down.
6. Data-quality report.
7. Insights summary and recommendations.
8. README and GitHub repository.
9. Demo video.

**Status:** source code, notebook, SQL, database schema, cleaning logs, insights, README and Power BI preparation materials are part of the local HCL package. A native .pbix and demo video still require manual completion.

## 10. Reported Implementation Results
The supplied project artefacts report total revenue **$3,711,927.09**, total profit **$1,195,672.60**, profit margin **32.21%**, **5,728** valid orders, **989** active customers, AOV **$648.03**, return rate **12.55%**, and YoY growth **18.16%**. These values are based on the synthetic dataset and should be reproduced by running the source pipeline.

## 11. Constraints and Risks
The dataset is synthetic. A native Power BI PBIX requires Power BI Desktop and is not included in the supplied ZIP. Test results in the repository are historical execution evidence and should be rerun before final evaluation.

## 12. Repository Traceability
**GitHub URL:** https://github.com/nkshhh11/sales-performance-dashboard

The repository is the project source location. The submission ZIP includes the full local project and binary deliverables; generated databases and large datasets may be regenerated by running the documented scripts.

## 13. References
- Python: https://docs.python.org/3/
- Pandas: https://pandas.pydata.org/docs/
- SQLite: https://www.sqlite.org/docs.html
- Streamlit: https://docs.streamlit.io/
- Power BI: https://learn.microsoft.com/power-bi/
- Project evidence: README.md, reports/kpis.json, reports/test_results.csv and docs/03_Final_Report.md.
