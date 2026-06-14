import sys
import os

sys.path.append(os.path.abspath(os.path.join(os.path.dirname(__file__), '..')))

from app.core.vector_store import (
    store_chunks,
    retrieve_chunks
)

chunks = [
    "Machine learning is a subset of AI.",
    "Football is a popular sport.",
    "FastAPI is used to build APIs."
]

store_chunks(chunks)

results = retrieve_chunks(
    "What is machine learning?"
)

print(results)