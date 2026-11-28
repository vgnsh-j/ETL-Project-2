from airflow import DAG
from airflow.operators.python import PythonOperator
from datetime import datetime
from etl_pipeline import run_etl

with DAG("etl_sales_pipeline", start_date=datetime(2026,1,1), schedule="@daily", catchup=False) as dag:
    etl_task = PythonOperator(task_id="extract_transform_load", python_callable=run_etl)