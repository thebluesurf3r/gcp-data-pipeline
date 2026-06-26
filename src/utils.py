# src/utils.py
from google.cloud import storage
from config import gcp_config

def get_storage_client():
    """Initializes and returns an authenticated GCS Client."""
    return storage.Client(project=gcp_config.GCP_PROJECT_ID)
