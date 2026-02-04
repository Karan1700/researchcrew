#!/usr/bin/env python
import os
import sys
import warnings
from pathlib import Path
import sys
BASE_DIR = Path(__file__).resolve().parent
OUTPUTS_DIR = BASE_DIR / "outputs"
OUTPUTS_DIR.mkdir(exist_ok=True)

topic = sys.argv[1]
run_id = sys.argv[2]

article = "...generated text..."

output_path = OUTPUTS_DIR / f"{run_id}.md"
with open(output_path, "w", encoding="utf-8") as f:
    f.write(article)

import logging
logging.getLogger("crewai").setLevel(logging.ERROR)


# ✅ Disable CrewAI emojis (CRITICAL for Windows)
os.environ["CREWAI_DISABLE_EMOJIS"] = "true"

from crew import Researchcrew

warnings.filterwarnings("ignore", category=SyntaxWarning, module="pysbd")


def run(topic: str, run_id: str):
    inputs = {"topic": topic}

    result = Researchcrew().crew().kickoff(inputs=inputs)

    os.makedirs("outputs", exist_ok=True)
    with open(f"outputs/{run_id}.md", "w", encoding="utf-8") as f:
        f.write(str(result))


if __name__ == "__main__":
    topic = sys.argv[1] if len(sys.argv) > 1 else "Stock Market"
    run_id = sys.argv[2] if len(sys.argv) > 2 else "default_run"

    print(f"Starting research on: {topic}")
    run(topic, run_id)
    print("Research completed")
