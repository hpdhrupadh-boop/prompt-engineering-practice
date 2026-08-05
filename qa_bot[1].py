"""
qa_bot.py
A simple question-answering script that answers questions ONLY
based on a given context, reducing hallucination by refusing to
answer when the information isn't provided.
"""

from openai import OpenAI
import os
from dotenv import load_dotenv, find_dotenv

# Load API key from .env file
_ = load_dotenv(find_dotenv())
client = OpenAI(api_key=os.getenv("OPENAI_API_KEY"))


def answer_question(context, question):
    response = client.chat.completions.create(
        model="gpt-4o-mini",
        messages=[
            {
                "role": "system",
                "content": (
                    "Answer the question ONLY using the given context. "
                    "If the answer isn't in the context, say "
                    "'I don't know based on the given information.'"
                ),
            },
            {"role": "user", "content": f"Context: {context}\n\nQuestion: {question}"},
        ],
        temperature=0,
    )
    return response.choices[0].message.content


if __name__ == "__main__":
    context = (
        "The Eiffel Tower was completed in 1889 and is located in Paris, "
        "France. It was designed by the engineering company of Gustave Eiffel."
    )

    questions = [
        "When was the Eiffel Tower built?",
        "Who designed the Eiffel Tower?",
        "How tall is the Eiffel Tower?",  # not in context - should say "I don't know"
    ]

    for q in questions:
        print(f"Q: {q}")
        print(f"A: {answer_question(context, q)}\n")
