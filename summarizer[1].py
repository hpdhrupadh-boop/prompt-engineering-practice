"""
summarizer.py
Takes a block of text and returns a concise 3-bullet-point summary
using the OpenAI API.
"""

from openai import OpenAI
import os
from dotenv import load_dotenv, find_dotenv

# Load API key from .env file
_ = load_dotenv(find_dotenv())
client = OpenAI(api_key=os.getenv("OPENAI_API_KEY"))


def summarize(text):
    response = client.chat.completions.create(
        model="gpt-4o-mini",
        messages=[
            {"role": "system", "content": "You summarize text in exactly 3 bullet points."},
            {"role": "user", "content": f"Summarize this:\n\n{text}"}
        ],
        temperature=0,
    )
    return response.choices[0].message.content


if __name__ == "__main__":
    article = """
    The Eiffel Tower is a wrought-iron lattice tower on the Champ de Mars
    in Paris, France. It is named after the engineer Gustave Eiffel, whose
    company designed and built the tower. Constructed from 1887 to 1889,
    it was initially criticized by some of France's leading artists and
    intellectuals for its design, but it has become a global cultural icon
    of France and one of the most recognizable structures in the world.
    """

    print("Original text:\n", article)
    print("\nSummary:\n", summarize(article))
