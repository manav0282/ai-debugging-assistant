"""analyzer.py

Contains functions to build prompts for the AI model and to parse/format responses.
"""

from textwrap import dedent
from ai_client import generate_ai_response

SYSTEM_PROMPT = dedent("""You are an experienced senior technical support engineer and API specialist.
You analyze API errors, JSON logs, and automation/workflow failures.

You ALWAYS respond in the following structure:

1. Error Category:
2. Root Cause:
3. Steps to Fix:
4. Notes for Engineering:

Be concise, specific, and practical. Assume the reader is a technical support engineer
who needs a clear, actionable analysis they can use to help a customer or escalate internally.
""")


def build_user_prompt(raw_error: str) -> str:
    """Build the user-facing prompt including the raw error."""
    template = dedent("""    Analyze the following error payload or log.

    Return the answer in this exact format:

    1. Error Category:
    2. Root Cause:
    3. Steps to Fix:
    4. Notes for Engineering:

    Here is the error payload or log:

    {error}
    """)
    return template.format(error=raw_error)


def analyze_error(raw_error: str) -> str:
    """Send the raw error string to the AI model and return the formatted analysis."""
    user_prompt = build_user_prompt(raw_error)
    analysis = generate_ai_response(SYSTEM_PROMPT, user_prompt)
    return analysis
