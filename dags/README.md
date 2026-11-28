# ETL Sales Pipeline - End-to-End ETL Testing

## Tech Stack (【entity-Deloitte¦canonical_name=Deloitte】 JD Covered)
- Python, Pytest - Automation Framework
- PySpark Logic (Pandas on local, PySpark on Databricks)
- Azure Databricks - ETL Execution
- Apache Airflow - Scheduling (dags/etl_dag.py)
- SQL - Source vs Target Validation
- Power BI - Dashboard Validation (total_amount > 0, no nulls)
- CI/CD - 【entity-GitHub¦canonical_name=GitHub】 Actions (like Jenkins / Azure DevOps)
- Git, VS Code, STLC, Agile

## ETL Flow
Source (dirty: 5 rows) -> Extract -> Transform (drop duplicates, drop nulls, calculate total_amount) -> Load Target (clean: 2 rows)

## How to Run
pip install pandas pytest
python etl_pipeline.py
pytest test_etl.py -v

## Test Cases
1. Row Count Validation
2. No Nulls Check
3. No Duplicates Check
4. Total Amount Calculation
5. Power BI Ready Check