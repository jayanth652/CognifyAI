from datetime import datetime, timedelta
from airflow import DAG
from airflow.operators.python import PythonOperator

DEFAULT_ARGS = {
    'owner': 'jayanth',
    'depends_on_past': False,
    'email_on_failure': False,
    'retries': 1,
    'retry_delay': timedelta(minutes=5),
}

with DAG(
    dag_id='cognify_ingest_pipeline',
    default_args=DEFAULT_ARGS,
    description='Ingest and process documents into KG',
    schedule_interval='@hourly',
    start_date=datetime(2025, 1, 1),
    catchup=False,
) as dag:

    def task_ingest_batch(**context):
        from pipeline.scripts.ingest_batch import ingest_csv
        ingest_csv('sample_data/sample_articles.csv')

    def task_extract(**context):
        from nlp.entity_extractor import extract_and_store
        extract_and_store()

    ingest_task = PythonOperator(task_id='ingest_batch', python_callable=task_ingest_batch)
    extract_task = PythonOperator(task_id='extract_entities', python_callable=task_extract)

    ingest_task >> extract_task
