#!/usr/bin/env python
import os
import sys
import warnings
from pathlib import Path
import logging

# ---------- PATH SETUP ----------
BASE_DIR = Path(__file__).resolve().parent
OUTPUTS_DIR = BASE_DIR / "outputs"
OUTPUTS_DIR.mkdir(exist_ok=True)

# ---------- LOGGING / ENV ----------
logging.getLogger("crewai").setLevel(logging.ERROR)
os.environ["CREWAI_DISABLE_EMOJIS"] = "true"
warnings.filterwarnings("ignore", category=SyntaxWarning, module="pysbd")

# ---------- IMPORT CREW ----------
from crew import Researchcrew


def run(topic: str, run_id: str):
    print(f"Starting research on: {topic}")

    inputs = {"topic": topic}

    # Run CrewAI
    result = Researchcrew().crew().kickoff(inputs=inputs)

    # Convert result to text
    article = str(result)

    # Write output (ONLY ONCE, CORRECT PATH)
    output_path = OUTPUTS_DIR / f"{run_id}.md"
    with open(output_path, "w", encoding="utf-8") as f:
        f.write(article)

    print(f"Research completed. Output saved to {output_path}")


if __name__ == "__main__":
    topic = sys.argv[1] if len(sys.argv) > 1 else "Stock Market"
    run_id = sys.argv[2] if len(sys.argv) > 2 else "default_run"

    run(topic, run_id)
