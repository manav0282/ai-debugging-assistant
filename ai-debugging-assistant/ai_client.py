"""ai_client.py

Thin wrapper around an LLM provider (OpenAI in this example).
You can swap this implementation for any other AI provider if needed.
"""

from openai import OpenAI
from config import OPENAI_API_KEY, OPENAI_MODEL


def generate_ai_response(system_prompt: str, user_prompt: str) -> str:
    """Send a prompt to the LLM and return the assistant's reply text."""
    if not OPENAI_API_KEY:
        raise RuntimeError(
            "OPENAI_API_KEY is not set. Please export it as an environment variable "
            "before running this script."
        )

    client = OpenAI(api_key=OPENAI_API_KEY)

    response = client.chat.completions.create(
        model=OPENAI_MODEL,
        messages=[
            {"role": "system", "content": system_prompt},
            {"role": "user", "content": user_prompt},
        ],
        temperature=0.2,
    )

    # Extract the text of the first choice
    return response.choices[0].message.content.strip()
