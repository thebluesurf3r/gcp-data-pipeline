# src/ingest.py
from src.utils import get_storage_client
from config import gcp_config

def upload_file_to_gcs(local_path, target_blob_name):
    """Uploads a local raw file into the GCS landing path."""
    client = get_storage_client()
    bucket = client.bucket(gcp_config.GCS_BUCKET_NAME)
    blob = bucket.blob(target_blob_name)
    
    print(f"Ingesting: {local_path} -> gs://{gcp_config.GCS_BUCKET_NAME}/{target_blob_name}")
    blob.upload_from_filename(local_path)
    print("Ingestion to landing bucket successful.")
