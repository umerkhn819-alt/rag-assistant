from app.core.vector_store import retrieve_chunks, store_chunks
from app.core.semantic_chunker import split_into_sentences
from app.services.llm_service import ask_llm

def process_document(text):
    # Split text into chunks (e.g. using sentences here or we can use another method)
    # Actually, we have split_into_sentences in semantic_chunker
    chunks = split_into_sentences(text)
    # Store chunks in vector db
    store_chunks(chunks)

def ask_question(question):
    chunks = retrieve_chunks(
        question,
        k=3
    )
    context = "\n\n".join(chunks)
    answer = ask_llm(
        question,
        context
    )
    return answer
