from pathlib import Path
from datetime import datetime

# -----------------------------
# PATH SETUP (ROBUST & SAFE)
# -----------------------------

SCRIPT_DIR = Path(__file__).resolve().parent
PROJECT_ROOT = SCRIPT_DIR.parent

RUNBOOK_PATH = PROJECT_ROOT / "runbooks_normalised" / "example-runbook.md"
OUTPUT_DIR = PROJECT_ROOT / "runbooks_summaries"

OUTPUT_DIR.mkdir(exist_ok=True)

# -----------------------------
# SECTION MATCHING RULES
# -----------------------------

SECTION_MAP = {
    "overview": ["purpose", "overview"],
    "prerequisites": ["prerequisite", "before you start"],
    "procedure": ["procedure", "steps", "process"],
    "failure_points": ["troubleshooting", "known issues", "common problems"],
    "escalation": ["escalation", "when to escalate"],
}


def match_section(heading: str):
    heading = heading.lower()
    for section_type, keywords in SECTION_MAP.items():
        for keyword in keywords:
            if keyword in heading:
                return section_type
    return None


# -----------------------------
# READ RUNBOOK
# -----------------------------

if not RUNBOOK_PATH.exists():
    raise FileNotFoundError(f"Runbook not found: {RUNBOOK_PATH}")

text = RUNBOOK_PATH.read_text(encoding="utf-8")

# -----------------------------
# PARSE MARKDOWN SECTIONS
# -----------------------------

sections = {}
current_heading = None

for line in text.splitlines():
    line = line.strip()

    if line.startswith("## "):
        current_heading = line.replace("## ", "").strip()
        sections[current_heading] = []
    elif current_heading:
        sections[current_heading].append(line)

# -----------------------------
# BUILD SUMMARY OBJECT
# -----------------------------

summary = {
    "title": RUNBOOK_PATH.stem.replace("-", " ").title(),
    "system": RUNBOOK_PATH.stem.replace("-", " ").title(),
    "overview": "",
    "prerequisites": [],
    "procedure": [],
    "failure_points": [],
    "escalation": [],
    "source_file": RUNBOOK_PATH.name,
    "generated": datetime.now().isoformat(),
}

for heading, content in sections.items():
    section_type = match_section(heading)
    if not section_type:
        continue

    cleaned = [line for line in content if line]

    if section_type == "overview" and cleaned:
        summary["overview"] = cleaned[0]

    elif section_type == "prerequisites":
        summary["prerequisites"] = [
            line.lstrip("- ").strip()
            for line in cleaned
            if line.startswith("-")
        ]

    elif section_type == "procedure":
        for line in cleaned:
            if line[:1].isdigit():
                summary["procedure"].append(line)
        summary["procedure"] = summary["procedure"][:7]

    elif section_type == "failure_points":
        summary["failure_points"] = [
            line.lstrip("- ").strip()
            for line in cleaned
            if line.startswith("-")
        ]

    elif section_type == "escalation":
        summary["escalation"] = cleaned


# -----------------------------
# RENDER MARKDOWN SUMMARY
# -----------------------------

def render_markdown(summary: dict) -> str:
    lines = []

    lines.append(f"# {summary['title']} — Summary\n")

    lines.append("## Runbook Overview")
    lines.append(summary["overview"] or "Not specified.")
    lines.append("")

    lines.append("## System / Service Covered")
    lines.append(summary["system"])
    lines.append("")

    lines.append("## Prerequisites")
    if summary["prerequisites"]:
        for item in summary["prerequisites"]:
            lines.append(f"- {item}")
    else:
        lines.append("None specified.")
    lines.append("")

    lines.append("## High-Level Procedure")
    if summary["procedure"]:
        for step in summary["procedure"]:
            lines.append(step)
    else:
        lines.append("Not specified.")
    lines.append("")

    lines.append("## Common Failure Points")
    if summary["failure_points"]:
        for issue in summary["failure_points"]:
            lines.append(f"- {issue}")
    else:
        lines.append("Not specified.")
    lines.append("")

    lines.append("## Escalation Guidance")
    if summary["escalation"]:
        for line in summary["escalation"]:
            lines.append(line)
    else:
        lines.append("Not specified.")
    lines.append("")

    lines.append("---")
    lines.append(f"_Source file: {summary['source_file']}_")
    lines.append(f"_Generated: {summary['generated']}_")

    return "\n".join(lines)


# -----------------------------
# WRITE OUTPUT FILE
# -----------------------------

output_markdown = render_markdown(summary)
output_path = OUTPUT_DIR / f"{RUNBOOK_PATH.stem}-summary.md"

output_path.write_text(output_markdown, encoding="utf-8")

print(f"✅ Summary generated successfully:")
print(output_path)
