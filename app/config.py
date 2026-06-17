import os

from dotenv import load_dotenv

load_dotenv()

GOOGLE_API_KEY = os.getenv("GOOGLE_API_KEY")

LLM_MODEL = os.getenv(
    "LLM_MODEL",
    "gemini-2.5-flash"
)

EMBEDDING_MODEL = os.getenv(
    "EMBEDDING_MODEL",
    "gemini-embedding-001"
)

VECTOR_STORE_URL = os.getenv(
    "VECTOR_STORE_URL",
    "./chroma_db"
)

CHUNK_SIZE = int(
    os.getenv("CHUNK_SIZE", 512)
)

CHUNK_OVERLAP = int(
    os.getenv("CHUNK_OVERLAP", 50)
)