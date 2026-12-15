# HCLTech Project 02 — RFM Customer Segmentation

**Student Name:** ____________________  
**Course:** B.Tech – Computer Science and Engineering  
**Year:** Second Year  
**Section:** CSE-26  
**Roll Number:** ____________________  
**Organization:** HCLTech

> **Evidence note:** This documentation is based on the supplied RFM SRS and the project reference README metrics available during preparation. The uploaded ZIP contained only the SRS DOCX and PDF. No full source pipeline, raw dataset, SQL scripts, Streamlit app, Power BI dashboard screenshots or test files were supplied for direct inspection. Synthetic reference metrics below are not real HCLTech/customer results.

## Abstract
RFM Customer Segmentation groups retail customers using Recency, Frequency and Monetary value. The supplied SRS specifies a repeatable workflow for synthetic transaction generation, data cleaning, SQLite loading, customer-level RFM calculation, segmentation, validation and dashboard-oriented reporting.

## 1. Introduction and Problem Statement
Transaction records are typically stored at order-line level, while retention decisions require customer-level behavioral summaries. This project specification defines a pipeline to clean transaction data, aggregate purchases, calculate RFM measures and assign interpretable segments.

## 2. Objectives
- Generate reproducible synthetic retail records.
- Clean and audit transaction data.
- Load cleaned data into a SQLite star schema.
- Calculate Recency, Frequency and Monetary values at a defined snapshot date.
- Assign customer segments and summarize KPIs.
- Reconcile SQL and Python outputs and prepare dashboard-ready results.

## 3. Scope
The SRS includes synthetic data generation, cleaning, SQLite loading, RFM analysis, validation, KPI reporting, charts/exports and a Streamlit dashboard. Live CRM integration, production database deployment and real customer-data processing are outside the specified scope.

## 4. Technologies
Python 3, pandas, NumPy, SQLite, Jupyter Notebook, Streamlit and optional Power BI Desktop are named in the SRS. Exact installed versions and full runtime verification are not available.

## 5. Dataset
The specification describes synthetic Online Retail-style data generated with random seed 42 and snapshot date 2025-12-31. Logical entities include Customer, Product and Transaction/Order Line. Reported analysis period: 2024-01-08 to 2025-12-30.

## 6. Methodology
1. Generate synthetic customer, product and transaction records.
2. Normalize fields, parse dates, handle duplicates/missing customer IDs and exclude refunds/negative quantities from sales RFM.
3. Record cleaning actions and row counts.
4. Load entities and transactions into SQLite with key constraints.
5. Calculate customer Recency, Frequency and Monetary values.
6. Assign segments and produce KPI summaries.
7. Validate integrity and compare SQL/Python outputs.
8. Export charts, summaries and dashboard-ready outputs.

## 7. RFM Definitions
- **Recency:** Days since the latest qualifying purchase relative to the snapshot date.
- **Frequency:** Count of distinct qualifying orders per customer.
- **Monetary:** Total qualifying sales revenue per customer.

Named segments in the SRS: Champions, Loyal Customers, Potential Loyalists, At Risk and Lost. Exact production scoring thresholds were not present in the supplied SRS and are not invented here.

## 8. Reference Demonstration Metrics
The reviewed reference README reports synthetic metrics: 1,000 master customers; 996 active RFM customers; 5,588 clean orders; 15,028 line items; 102,441 units; clean revenue USD 1,873,294.55; AOV USD 335.24; CLV USD 1,880.82; 848 repeat customers (85.14%); average repeat gap 56.77 days. Refund exclusions: 320 rows, 1,978 units, USD 36,456.85.

Reference segment revenue: Champions USD 869,092.25; At Risk USD 400,973.80; Loyal Customers USD 396,198.20; Lost USD 136,504.60; Potential Loyalists USD 70,525.70. These are synthetic reference outputs, not actual business results and were not independently recalculated in this repository.

## 9. Validation
The SRS acceptance criteria require uniqueness, null, range and referential-integrity checks; SQL/Python RFM parity; reproducible KPI/data-quality/test artifacts; and clear segment communication. The reference README reports 6/6 tests passing, but test files/logs were not supplied for a fresh run.

## 10. Limitations
The uploaded archive contained only SRS DOCX/PDF. Full pipeline scripts, source datasets, SQL files, dashboard source, Power BI assets, screenshots and test artifacts were not available for inspection. The notebook in this repository is a demonstration and synthetic fallback, not a verified full implementation.

## 11. Future Scope
Validate against an approved real dataset, configure snapshot date/currency, improve segment thresholds with business validation, integrate CRM systems under appropriate approvals and measure campaign outcomes.

## 12. Conclusion
The SRS defines a reproducible customer analytics workflow based on RFM. The available materials support documentation of the intended system and a demonstration notebook, but the full end-to-end implementation must be added and tested before claiming a complete deployed solution.

## References
1. Supplied file: RFM_Customer_Segmentation_SRS.docx.
2. Reference project README: https://github.com/prathamsanidhy-arch/RFM-Customer-Segmentation (used only for synthetic example metrics; not the student's repository).
3. Student repository folder: https://github.com/nkshhh11/sales-performance-dashboard/tree/main/RFM-Customer-Segmentation
