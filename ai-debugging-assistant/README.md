# AI Debugging Assistant – API & Workflow Error Analyzer

Author: **Manav Patel**

This project demonstrates how I use AI to analyze API errors, JSON logs, and workflow issues in a technical support environment.
It is designed as a lightweight **AI-assisted debugging assistant** that takes raw error payloads and returns:

1. **Error Category** (e.g., authentication issue, schema mismatch, permission problem, automation conflict)
2. **Probable Root Cause**
3. **Suggested Troubleshooting Steps**
4. **Notes for Engineering** (for escalations)

The goal is to standardize analysis, reduce time-to-diagnosis, and improve the clarity of communication with customers and engineering teams.

---

## Project Structure

- `main.py` – Simple CLI tool to analyze an error file and print structured AI output.
- `analyzer.py` – Builds prompts and formats AI responses.
- `ai_client.py` – Thin wrapper around an LLM provider (OpenAI in this example).
- `config.py` – Loads environment variables (e.g., API key, model).
- `requirements.txt` – Python dependencies.
- `examples/api_error.json` – Sample API error payload.
- `examples/automation_error.json` – Sample automation/logic error payload.

---

## How It Works

1. You pass a file containing a JSON error or raw error text:
   ```bash
   python main.py examples/api_error.json
   ```

2. The tool:
   - Reads the file contents
   - Builds a structured prompt for the LLM
   - Calls the AI model using the `ai_client.py` wrapper
   - Prints a standardized analysis with:
     - Error Category  
     - Root Cause  
     - Steps to Fix  
     - Notes for Engineering  

This mirrors how I use AI day-to-day in technical support to speed up debugging and make complex issues easier to understand.

---

## Setup & Usage

### 1. Create a virtual environment (optional but recommended)

```bash
python -m venv .venv
source .venv/bin/activate   # macOS / Linux
# OR
.venv\Scripts\activate    # Windows
```

### 2. Install dependencies

```bash
pip install -r requirements.txt
```

### 3. Set your OpenAI API key

Set an environment variable:

```bash
export OPENAI_API_KEY="your_api_key_here"   # macOS / Linux
# OR
set OPENAI_API_KEY="your_api_key_here"      # Windows
```

You can also create a `.env` file and use tools like `python-dotenv` if you prefer.

### 4. Run the analyzer

```bash
python main.py examples/api_error.json
```

You should see output similar to:

```text
=== AI Debugging Assistant ===

Error Category:
  Authentication Failure

Root Cause:
  The API key is invalid, expired, or missing required permissions.

Steps to Fix:
  1. Verify the API key in your project settings.
  2. Regenerate a new key if needed.
  3. Confirm that required scopes are enabled.

Notes for Engineering:
  Only needed if a valid key still fails; check recent auth changes on the service.
```

---

## Example Prompt Logic

The prompt instructs the AI model to:

- Classify the error into a high-level category
- Provide a concise root cause
- Suggest practical next steps for the support engineer or end user
- Add optional notes for engineering if escalation is required

This is the same logic I use when I paste logs or payloads into AI tools (ChatGPT, Gemini, Claude, Cursor, etc.) to accelerate debugging.

---

## Notes

- This project is intentionally simple and framework-agnostic.
- It can be easily extended to:
  - Output JSON instead of plain text
  - Integrate into a web UI or Slack bot
  - Attach analysis back to tickets in tools like Zendesk, Jira, or Salesforce

This codebase serves as a concrete example of how I leverage AI in my technical support workflow.
