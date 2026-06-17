import chromadb

from app.config import VECTOR_STORE_URL

client = chromadb.PersistentClient(
    path=VECTOR_STORE_URL
)

collection = (
    client.get_or_create_collection(
        name="documents"
    )
)