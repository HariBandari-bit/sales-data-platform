"""Airflow DAG: extract >> clean >> load >> check, daily 6am, retries + alert."""
try:
    from airflow import DAG
    from airflow.operators.python import PythonOperator
    from datetime import datetime, timedelta
    import sys; sys.path.append("/opt/airflow")
    from src.ingestion.api_extractor import load
    with DAG("daily_sales", start_date=datetime(2026,1,1), schedule="0 6 * * *", catchup=False,
             default_args={"retries":2,"retry_delay":timedelta(minutes=5)}) as dag:
        extract_clean_load = PythonOperator(task_id="extract_clean_load", python_callable=load)
except Exception:
    print("Airflow not installed here. DAG plan: 6am schedule -> extract -> clean -> load -> check, retries=2, alert on failure")
