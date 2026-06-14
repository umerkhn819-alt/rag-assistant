import chromadb
from sentence_transformers import SentenceTransformer

client = chromadb.Client()

collection = client.get_or_create_collection(
    name="documents"
)

embedding_model = SentenceTransformer(
    "all-MiniLM-L6-v2"
)

def store_chunks(chunks):
    for idx, chunk in enumerate(chunks):
        embedding = embedding_model.encode(
            chunk
        ).tolist()
        collection.add(
            ids=[str(idx)],
            embeddings=[embedding],
            documents=[chunk]
        )

def retrieve_chunks(query, k=3):
    query_embedding = embedding_model.encode(
        query
    ).tolist()
    results = collection.query(
        query_embeddings=[query_embedding],
        n_results=k
    )
    return results["documents"][0]