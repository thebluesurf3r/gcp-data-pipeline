# main.py
import os
from src.ingest import upload_file_to_gcs
from src.pyspark_transform import run_spark_transformation

def run_pipeline():
    print("\n=============================================")
    print("   STARTING CORE SPARKS & STORAGE PIPELINE   ")
    print("=============================================\n")
    
    local_data_file = os.path.join("data", "mock_transactions.csv")
    cloud_blob_name = "landing/daily_transactions.csv"
    
    # Step 1: Execute Land Ingestion
    upload_file_to_gcs(local_data_file, cloud_blob_name)
    
    # Step 2: Handoff data pointer directly to PySpark Compute Layer
    run_spark_transformation(cloud_blob_name)
    
    print("\n=============================================")
    print("       PIPELINE SUCCESSFULLY TERMINATED      ")
    print("=============================================\n")

if __name__ == "__main__":
    run_pipeline()
