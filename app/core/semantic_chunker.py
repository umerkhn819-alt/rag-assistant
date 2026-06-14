from sentence_transformers import SentenceTransformer
import numpy as np
import re

def split_into_sentences(text):
    sentences = re.split(r'(?<=[.!?])\s+', text)
    return [s.strip() for s in sentences if s.strip()]

def cosine_similarity(a, b):
    return np.dot(a, b) / (
        np.linalg.norm(a) * np.linalg.norm(b)
    )

def calculate_similarities(sentences):

    embeddings = model.encode(sentences)
    similarities = []

    for i in range(len(embeddings) - 1):
        score = cosine_similarity(
            embeddings[i],
            embeddings[i + 1]
        )
        similarities.append(score)
    return similarities
def calculate_threshold(similarities):

    mean = np.mean(similarities)
    std = np.std(similarities)

    threshold = mean - std

    return threshold

def semantic_chunk_text(text):

    sentences = split_into_sentences(text)

    if len(sentences) < 2:
        return [text]

    similarities = calculate_similarities(sentences)

    threshold = calculate_threshold(similarities)

    chunks = []

    current_chunk = [sentences[0]]

    for i, similarity in enumerate(similarities):

        if similarity < threshold:

            chunks.append(
                " ".join(current_chunk)
            )

            current_chunk = []

        current_chunk.append(
            sentences[i + 1]
        )

    if current_chunk:
        chunks.append(
            " ".join(current_chunk)
        )

    return chunks
model = SentenceTransformer(
    "sentence-transformers/all-MiniLM-L6-v2"
)