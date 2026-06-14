from app.core.vector_store import retrieve_chunks
from app.services.llm_service import ask_llm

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