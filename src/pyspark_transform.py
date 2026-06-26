# src/pyspark_transform.py
from pyspark.sql import SparkSession
from pyspark.sql.functions import col, to_date, current_timestamp
from config import gcp_config

def run_spark_transformation(source_blob_name):
    """Executes distributed PySpark processing over GCS data and writes to BigQuery."""
    print("Initializing Spark Session with Google Cloud BigQuery dependencies...")

    spark = SparkSession.builder \
        .appName("GCP-PySpark-Pipeline") \
        .config("spark.jars.packages", gcp_config.SPARK_BQ_JAR) \
        .getOrCreate()

    gcs_input_path = f"gs://{gcp_config.GCS_BUCKET_NAME}/{source_blob_name}"
    target_bq_table = f"{gcp_config.BQ_DATASET_ID}.{gcp_config.BQ_TABLE_ID}"

    print(f"Reading data asynchronously from: {gcs_input_path}")
    df_raw = spark.read.format("csv") \
        .option("header", "true") \
        .option("inferSchema", "true") \
        .load(gcs_input_path)

    print("Applying DataFrame Transformations & Schema Enforcements...")
    df_transformed = df_raw \
        .withColumn("transaction_amount", col("transaction_amount").cast("decimal(18,2)")) \
        .withColumn("transaction_date", to_date(col("transaction_timestamp"))) \
        .withColumn("processed_at", current_timestamp()) \
        .filter(col("transaction_amount") > 0)

    print(f"Streaming partitioned payload into BigQuery Destination: {target_bq_table}")
    df_transformed.write \
        .format("bigquery") \
        .option("table", target_bq_table) \
        .option("temporaryGcsBucket", gcp_config.GCS_SPARK_TEMP_BUCKET) \
        .mode("append") \
        .save()

    print("PySpark execution successfully torn down.")
    spark.stop()

if __name__ == "__main__":
    import sys
    blob = sys.argv[1] if len(sys.argv) > 1 else "landing/daily_transactions.csv"
    run_spark_transformation(blob)
