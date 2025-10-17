# Airflow_Depi DAG Project

## 📘 Overview
This project demonstrates a simple Apache Airflow DAG that runs inside Docker.  
The DAG consists of three tasks executed in order:

1. **Print Current Date** (BashOperator)  
2. **Print Welcome Message** (PythonOperator)  
3. **Generate Random Number** (PythonOperator)

---

## ⚙️ Setup Instructions
1. Clone this repository.
2. Run Airflow with Docker:
   ```bash
   docker compose up airflow-init
   docker compose up -d
