import streamlit as st
from pathlib import Path

# -----------------------------
# PATHS
# -----------------------------

PROJECT_ROOT = Path(__file__).resolve().parent
SUMMARY_DIR = PROJECT_ROOT / "runbooks_summaries"

# -----------------------------
# PAGE SETUP
# -----------------------------

st.set_page_config(
    page_title="Runbook Accelerator",
    layout="wide"
)

st.title("Runbook Accelerator")
st.caption("Read-only summaries generated from existing runbooks")

# -----------------------------
# LOAD AVAILABLE SUMMARIES
# -----------------------------

summary_files = sorted(SUMMARY_DIR.glob("*-summary.md"))

if not summary_files:
    st.warning("No runbook summaries found. Run the parser script first.")
    st.stop()

# -----------------------------
# SIDEBAR
# -----------------------------

st.sidebar.header("Available Runbooks")

selected_file = st.sidebar.radio(
    "Select a runbook",
    summary_files,
    format_func=lambda p: p.stem.replace("-summary", "").replace("-", " ").title()
)

# -----------------------------
# DISPLAY SUMMARY
# -----------------------------

summary_text = selected_file.read_text(encoding="utf-8")

st.markdown(summary_text)
