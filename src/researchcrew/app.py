import streamlit as st
import subprocess
import sys
import time
import uuid
import os
from pathlib import Path

BASE_DIR = Path(__file__).resolve().parent
MAIN_PY = BASE_DIR / "main.py"
OUTPUTS_DIR = BASE_DIR / "outputs"
OUTPUTS_DIR.mkdir(exist_ok=True)


st.set_page_config(
    page_title="AI Research SaaS",
    page_icon="📊",
    layout="wide"
)

# ---------- SIDEBAR ----------
with st.sidebar:
    st.title("📊 AI Research SaaS")
    st.caption("CrewAI multi-agent system")
    st.divider()

    topic = st.text_input(
        "Research Topic",
        placeholder="Stock Market, AI, Climate Change"
    )

    run = st.button("🚀 Run Research")

# ---------- MAIN ----------
st.title("📈 Research Dashboard")

# ✅ FIX OPTION A: Tabs instead of columns
tab_logs, tab_output = st.tabs(["🧠 Live Logs", "📄 Article Output"])

with tab_logs:
    log_area = st.empty()

with tab_output:
    output_area = st.empty()

if run and topic:
    run_id = str(uuid.uuid4())  # unique ID per run

    with st.spinner("🧠 Agents are working..."):
        env = os.environ.copy()
        env["CREWAI_DISABLE_EMOJIS"] = "true"
        env["PYTHONUTF8"] = "1"

        process = subprocess.Popen(
            [sys.executable, str(MAIN_PY), topic, run_id],
            stdout=subprocess.PIPE,
            stderr=subprocess.STDOUT,
            text=True,
            encoding="utf-8",
            errors="ignore",
            env=env
        )


        logs = ""
        for line in iter(process.stdout.readline, ""):
            logs += line
            log_area.code(logs)

        process.stdout.close()
        process.wait()

    st.success("✅ Research completed")

    # ---------- LOAD OUTPUT ----------
    output_path = OUTPUTS_DIR / f"{run_id}.md"

    if output_path.exists():
        with open(output_path, "r", encoding="utf-8") as f:
            output_area.markdown(f.read())
    else:
        output_area.error("❌ Output file was not generated.")


# ---------- FOOTER ----------
st.divider()
st.caption("Built with ❤️ using Streamlit & CrewAI")
