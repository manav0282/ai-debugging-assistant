import os

# Simple config module for environment-based settings

OPENAI_API_KEY = os.getenv("OPENAI_API_KEY", "")
OPENAI_MODEL = os.getenv("OPENAI_MODEL", "gpt-4.1-mini")  # Can be changed as needed

# We keep this importable even if the key is missing; main.py will check.
