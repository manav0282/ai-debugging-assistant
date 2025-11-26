"""main.py

Entry point for the AI Debugging Assistant CLI.
"""

import sys
from pathlib import Path
from analyzer import analyze_error
from config import OPENAI_API_KEY


def read_file(path: Path) -> str:
    """Read file contents as text."""
    return path.read_text(encoding="utf-8")


def main():
    if len(sys.argv) < 2:
        print("Usage: python main.py <path_to_error_file>")
        sys.exit(1)

    if not OPENAI_API_KEY:
        print("ERROR: OPENAI_API_KEY is not set. Please export it before running.")
        sys.exit(1)

    error_file = Path(sys.argv[1])

    if not error_file.exists():
        print(f"ERROR: File not found: {error_file}")
        sys.exit(1)

    raw_error = read_file(error_file)

    print("=== AI Debugging Assistant ===\n")
    try:
        analysis = analyze_error(raw_error)
    except Exception as e:
        print("An error occurred while calling the AI model:", e)
        sys.exit(1)

    print(analysis)


if __name__ == "__main__":
    main()
