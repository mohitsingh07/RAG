import uuid

from google import genai

from app.chunking import chunk_text
from app.embeddings import get_embedding
from app.vector_store import collection

from app.config import (
    GOOGLE_API_KEY,
    LLM_MODEL
)

client = genai.Client(
    api_key=GOOGLE_API_KEY
)

documents = {}

def ingest_document(
    title: str,
    content: str
):

    doc_id = str(uuid.uuid4())

    chunks = chunk_text(content)

    ids = []
    embeddings = []
    metadatas = []

    for idx, chunk in enumerate(chunks):

        chunk_id = f"{doc_id}_{idx}"

        embedding = get_embedding(chunk)

        ids.append(chunk_id)

        embeddings.append(embedding)

        metadatas.append(
            {
                "doc_id": doc_id,
                "title": title,
                "chunk": chunk
            }
        )

    collection.add(
        ids=ids,
        documents=chunks,
        embeddings=embeddings,
        metadatas=metadatas
    )

    documents[doc_id] = {
        "doc_id": doc_id,
        "title": title
    }

    return {
    "doc_id": doc_id,
    "chunks_indexed": len(chunks),
    "status": "success"
}


def retrieve_context(
    question: str,
    k: int = 3
):
    question_embedding = get_embedding(question)

    result = collection.query(
        query_embeddings=[question_embedding],
        n_results=k
    )

    return result


def query_document(
    question: str
):

    result = retrieve_context(question)

    chunks = result["documents"][0]

    sources = result["metadatas"][0]

    context = "\n\n".join(chunks)

    prompt = f"""
You are a helpful assistant.

Answer ONLY from the provided context.

Context:
{context}

Question:
{question}
"""

    response = client.models.generate_content(
        model=LLM_MODEL,
        contents=prompt
    )

    return {
        "answer": response.text,
        "sources": sources
    }


def get_documents():

    return list(
        documents.values()
    )