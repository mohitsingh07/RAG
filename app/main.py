from fastapi import FastAPI, HTTPException
from fastapi.responses import PlainTextResponse

from app.schemas import (
    IngestRequest,
    QueryRequest,
    EvaluateRequest
)

from app.rag_service import (
    ingest_document,
    query_document,
    get_documents
)

from app.evaluation_service import (
    evaluate_test_cases
)

from app.metrics import (
    documents_ingested_total,
    queries_processed_total,
    get_metrics
)

app = FastAPI(
    title="Document QA Service",
    version="1.0.0"
)

@app.post("/ingest")
def ingest(request: IngestRequest):

    if not request.content.strip():
        raise HTTPException(
            status_code=400,
            detail="Document content cannot be empty"
        )

    result = ingest_document(
        title=request.title,
        content=request.content
    )

    documents_ingested_total.inc()

    return result

@app.post("/query")
def query(request: QueryRequest):

    if not request.question.strip():
        raise HTTPException(
            status_code=400,
            detail="Question cannot be empty"
        )

    queries_processed_total.inc()

    return query_document(
        request.question
    )


@app.get("/documents")
def documents():

    return get_documents()


@app.post("/evaluate")
def evaluate(
    request: EvaluateRequest
):

    return evaluate_test_cases(
        request.test_cases
    )


@app.get(
    "/metrics",
    response_class=PlainTextResponse
)
def metrics():

    return get_metrics()