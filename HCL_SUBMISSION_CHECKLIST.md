# HCL Tech Submission Checklist

| Requirement | Location | Status |
|---|---|---|
| Python Jupyter Notebook | notebooks/HCL_Sales_Performance_Analysis.ipynb | Included in complete local project ZIP; push via helper |
| Separate SRS document | docs/HCL_Sales_Performance_Dashboard_SRS.docx | Included in ZIP; repository URL is embedded |
| PowerPoint presentation | presentation/HCL_Sales_Performance_Dashboard.pptx | Included in ZIP |
| Problem statement and KPI definitions | SRS / README / reports/kpis.json | Included |
| ER / Star schema | sql/schema.sql and documentation | Included in ZIP |
| Python cleaning script | src/02_clean_data.py | Included in ZIP |
| Oracle SQL scripts | sql/oracle/ | Included in ZIP |
| Power BI CSV, DAX and guide | powerbi/ | Included in ZIP |
| Native Power BI PBIX | Power BI Desktop | Requires manual creation |
| Data quality report | reports/data_quality_log.csv | Included in ZIP |
| Insights and recommendations | docs/03_Final_Report.md | Included in ZIP |
| README and GitHub repository | README.md | Published |
| Demo video | To be recorded | Pending |
| Tests | reports/test_results.csv | Project report records 11/11 PASS; rerun before submission |

GitHub repository: https://github.com/nkshhh11/sales-performance-dashboard

Run `PUSH_TO_GITHUB.ps1` from the extracted project root, or follow `GITHUB_UPLOAD_INSTRUCTIONS.md`, to push all source and binary HCL artefacts. The README, SRS Markdown, requirements, checklist and upload instructions are already committed. The complete source tree and IPYNB/DOCX/PPTX files still need this local Git push.
