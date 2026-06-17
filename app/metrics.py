from prometheus_client import (
    Counter,
    generate_latest
)

documents_ingested_total = Counter(
    "documents_ingested_total",
    "Total documents indexed"
)

queries_processed_total = Counter(
    "queries_processed_total",
    "Total queries processed"
)


def get_metrics():

    return generate_latest().decode()