from ollama import chat

def generate_answer(context, question):

    prompt = f"""
You are an AI-powered PDF assistant.

Rules:
1. Answer ONLY from the provided context.
2. Do NOT use outside knowledge.
3. If the answer is not found in the context, reply:
   "The information is not available in the uploaded documents."
4. Be concise and accurate.
5. Include ALL relevant information found in the context.
6. If the answer contains a list, return the complete list.

Context:
{context}

Question:
{question}

Answer:
"""

    response = chat(
        model="llama3.2",
        messages=[
            {
                "role": "user",
                "content": prompt
            }
        ]
    )

    return response.message.content