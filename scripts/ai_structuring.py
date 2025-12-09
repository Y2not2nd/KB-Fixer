from pathlib import Path
import ollama
from datetime import datetime

# -----------------------------
# PATH SETUP
# -----------------------------

SCRIPT_DIR = Path(__file__).resolve().parent
PROJECT_ROOT = SCRIPT_DIR.parent

RUNBOOK_PATH = PROJECT_ROOT / "runbooks_normalised" / "2.md"
AI_OUTPUT_DIR = PROJECT_ROOT / "runbooks_ai"

AI_OUTPUT_DIR.mkdir(exist_ok=True)

# -----------------------------
# LOAD RUNBOOK
# -----------------------------

if not RUNBOOK_PATH.exists():
    raise FileNotFoundError(f"Runbook not found: {RUNBOOK_PATH}")

runbook_text = RUNBOOK_PATH.read_text(encoding="utf-8")

# -----------------------------
# AI PROMPT (STRICT + SAFE)
# -----------------------------

PROMPT = f"""
You are reformatting an IT runbook.

Rules:
- Do NOT invent steps
- Do NOT change meaning
- Do NOT decide if steps are correct
- Do NOT add new information
- the environment is mainly M365 and Azure

Your task:
- Reformat the text into a readable structure
- Improve clarity and formatting only
- when nessary, add suggestions as "Notes" sections at the end of relevant sections e.g. location of password reset in m365, add the comand if they firget (add sfc if they say check disk health)
- Group content under the following section headers only:

Context / Overview
Prerequisites
Procedure
Known Issues / Troubleshooting
Escalation
Notes

Only use information already present in the text.



Runbook text:
----------------
{runbook_text}
----------------

Return the reformatted runbook using Markdown with the headers listed above.
"""

# -----------------------------
# CALL OLLAMA
# -----------------------------

response = ollama.chat(
    model="mistral",
    messages=[
        {
            "role": "user",
            "content": PROMPT
        }
    ]
)

ai_output = response["message"]["content"]

# -----------------------------
# WRITE OUTPUT FILE
# -----------------------------

timestamp = datetime.now().strftime("%Y%m%d_%H%M%S")
output_path = AI_OUTPUT_DIR / f"{RUNBOOK_PATH.stem}-ai-{timestamp}.md"

output_path.write_text(ai_output, encoding="utf-8")

print("✅ AI-enhanced runbook generated:")
print(output_path)
import sys
sys.exit(0)
