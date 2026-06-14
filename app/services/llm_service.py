from openai import OpenAI
import os

client = OpenAI(
    base_url="https://openrouter.ai/api/v1",
    api_key=os.getenv("OPENROUTER_API_KEY")
)

def ask_llm(question, context):

    prompt = f"""
You are a helpful AI assistant.

Use the provided context as your primary source.

If the answer is not fully available in the context,
you may use your own knowledge but clearly separate it.

Context:
{context}

Question:
{question}
"""

    response = client.chat.completions.create(
        model="openrouter/auto",
        messages=[
            {
                "role": "user",
                "content": prompt
            }
        ]
    )

    return response.choices[0].message.content