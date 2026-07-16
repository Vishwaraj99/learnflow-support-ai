import os
from dotenv import load_dotenv
from openai import OpenAI

load_dotenv()

MODEL = "openrouter/auto"


def generate_response(question: str, context: list):

    # No FAQ found
    if not context:
        return "I couldn't find that information in our knowledge base."

    api_key = os.getenv("OPENROUTER_API_KEY")

    # If no API key is available (e.g. GitHub Actions),
    # return the FAQ answer directly instead of crashing.
    if not api_key:
        return context[0]["answer"]

    client = OpenAI(
        api_key=api_key,
        base_url="https://openrouter.ai/api/v1",
    )

    faq_context = ""

    for faq in context:
        faq_context += (
            f"Question: {faq['question']}\n"
            f"Answer: {faq['answer']}\n\n"
        )

    prompt = f"""
You are LearnFlow's AI customer support assistant.

Rules:
1. Answer ONLY using the FAQ context.
2. Never use outside knowledge.
3. If the answer is not present in the FAQ context, reply exactly:

I couldn't find that information in our knowledge base.

FAQ Context:

{faq_context}

Customer Question:
{question}
"""

    try:
        completion = client.chat.completions.create(
            model=MODEL,
            messages=[
                {
                    "role": "user",
                    "content": prompt
                }
            ],
            temperature=0
        )

        return completion.choices[0].message.content.strip()

    except Exception:
        return context[0]["answer"]