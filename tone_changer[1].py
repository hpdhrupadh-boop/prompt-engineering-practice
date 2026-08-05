"""
tone_changer.py
Rewrites a given piece of text in a specified tone (e.g., formal,
casual, professional) while preserving the original meaning.
"""

from openai import OpenAI
import os
from dotenv import load_dotenv, find_dotenv

# Load API key from .env file
_ = load_dotenv(find_dotenv())
client = OpenAI(api_key=os.getenv("OPENAI_API_KEY"))


def change_tone(text, tone):
    response = client.chat.completions.create(
        model="gpt-4o-mini",
        messages=[
            {
                "role": "system",
                "content": f"Rewrite the user's text in a {tone} tone. Keep the meaning the same.",
            },
            {"role": "user", "content": text},
        ],
        temperature=0,
    )
    return response.choices[0].message.content


if __name__ == "__main__":
    original = "Hey can you send me that file when you get a chance?"

    for tone in ["formal", "casual", "professional"]:
        print(f"--- {tone.capitalize()} ---")
        print(change_tone(original, tone))
        print()
