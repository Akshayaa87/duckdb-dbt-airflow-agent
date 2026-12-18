export AIRFLOW_HOME=~/duckdb-dbt-airflow-agent/airflow_home
mkdir -p "$AIRFLOW_HOME/dags"
pip install apache-airflow
airflow db migrate
