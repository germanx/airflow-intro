# Airflow

## pip

source venv/bin/activate
pip freeze > requirements.txt

pip install apache-airflow==3.0.4
pip install apache-airflow-providers-postgres==6.1.3
pip install requests

## docker

docker compose up
docker compose up --build

- exec
  /bin/bash

airflow tasks test DAG task

airflow dags list
airflow assets list

airflow assets materialize --name user
