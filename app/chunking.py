import tiktoken

from app.config import (
    CHUNK_SIZE,
    CHUNK_OVERLAP
)

encoding = tiktoken.get_encoding(
    "cl100k_base"
)


def chunk_text(text: str):

    tokens = encoding.encode(text)

    chunks = []

    start = 0

    while start < len(tokens):

        end = start + CHUNK_SIZE

        chunk_tokens = tokens[start:end]

        chunk_text = encoding.decode(
            chunk_tokens
        )

        chunks.append(chunk_text)

        start += (
            CHUNK_SIZE
            - CHUNK_OVERLAP
        )

    return chunks