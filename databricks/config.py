# AWS S3 Configuration

S3_BUCKET = "saas-analytics-platform-data-321323528849-us-east-1-an"

S3_RAW_PREFIX = "raw"
S3_CURATED_PREFIX = "curated"

# Source paths
CUSTOMERS_SOURCE_PATH = (
    f"s3://{S3_BUCKET}/{S3_RAW_PREFIX}/customers/customers.csv"
)

EVENTS_SOURCE_PATH = (
    f"s3://{S3_BUCKET}/{S3_RAW_PREFIX}/events/events.json"
)

# Gold export path
GOLD_EXPORT_BASE_PATH = (
    f"s3://{S3_BUCKET}/{S3_CURATED_PREFIX}/gold"
)

# Databricks catalog and schemas
CATALOG = "saas_analytics"

BRONZE_SCHEMA = "bronze"
SILVER_SCHEMA = "silver"
GOLD_SCHEMA = "gold"