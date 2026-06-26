# GCP Data Pipeline Setup

This repository contains an end-to-end data pipeline demonstrating file ingestion to Google Cloud Storage (GCS) and PySpark-based data transformation writing directly into Google BigQuery.

## Quick Start
1. Ensure your GCP credentials are set:
   `export GOOGLE_APPLICATION_CREDENTIALS="/path/to/your/key.json"`
2. Install dependencies:
   `pip install -r requirements.txt`
3. Update `config/gcp_config.py` with your GCP project details.
4. Run the pipeline:
   `python main.py`
