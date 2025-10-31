from airflow import DAG
from airflow.operators.python import PythonOperator
from datetime import datetime, timedelta
from fetch_weather import fetch_and_store

default_args = {
    "owner": "airflow",
    "retries": 1,
    "retry_delay": timedelta(minutes=5),
}

with DAG(
    dag_id="weather_pipeline",
    default_args=default_args,
    description="Fetch daily weather data and store in MongoDB",
    start_date=datetime(2025, 10, 30),
    schedule="@daily",
    catchup=False,
) as dag:

    fetch_weather_task = PythonOperator(
        task_id="fetch_and_store",
        python_callable=fetch_and_store,
    )

    fetch_weather_task