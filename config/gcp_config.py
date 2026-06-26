# config/gcp_config.py

GCP_PROJECT_ID = "your-gcp-sandbox-project-id"
GCS_BUCKET_NAME = "your-unique-raw-data-bucket"
GCS_SPARK_TEMP_BUCKET = "your-temporary-spark-gcs-bucket" # Required by BQ Connector

BQ_DATASET_ID = "analytics_dataset"
BQ_TABLE_ID = "fact_transactions"

# Maven coordinates for the Spark-BigQuery Connector
SPARK_BQ_JAR = "com.google.cloud.spark:spark-bigquery-with-dependencies_2.12:0.30.0"
