import streamlit as st
import sys
import os

# Add the root directory to sys.path to fix ModuleNotFoundError
sys.path.append(os.path.abspath(os.path.join(os.path.dirname(__file__), '..')))

from app.core.semantic_chunker import (
    semantic_chunk_text,
    split_into_sentences,
    calculate_similarities
)

text = """
Machine learning is a subset of AI.
Supervised learning uses labeled data.
Neural networks are powerful models.

Football is the most popular sport.
The FIFA World Cup attracts millions.

Python is a programming language.
FastAPI is used for APIs.
"""

chunks = semantic_chunk_text(text)

for i, chunk in enumerate(chunks):

    print("\n")
    print("=" * 50)

    print(f"Chunk {i+1}")

    print(chunk)