from airflow import DAG
from airflow.operators.bash import BashOperator
from airflow.operators.python import PythonOperator
from datetime import datetime
import random

def print_welcome():
    print("Welcome to Airflow, Abdelrahman Hesham Salama!")

def generate_random_number():
    num = random.randint(1, 100)
    with open("/tmp/random.txt", "w") as f:
        f.write(str(num))
    print(f"Random number {num} saved to /tmp/random.txt")

with DAG(
    dag_id='Airflow_Depi',
    start_date=datetime(2025, 10, 17),
    schedule_interval=None,
    catchup=False
) as dag:

    print_date = BashOperator(
        task_id='print_date',
        bash_command='date'
    )

    welcome_task = PythonOperator(
        task_id='welcome_task',
        python_callable=print_welcome
    )

    random_task = PythonOperator(
        task_id='random_task',
        python_callable=generate_random_number
    )

    print_date >> welcome_task >> random_task
