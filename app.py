"""CrewAI crew: two roles, sequential tasks, one local model endpoint.

Run in the CrewAI environment: python app.py  ->  http://127.0.0.1:8798
"""

from __future__ import annotations

import sys
from pathlib import Path

from fastapi import FastAPI

ROOT = Path(__file__).parent
sys.path.insert(0, str(ROOT))

import ui  # noqa: E402
import weblab  # noqa: E402
from crew import build_crew  # noqa: E402
from labkit.mock_openai import MockOpenAI  # noqa: E402

REPO = "https://github.com/Irfandroid/ai-lab-crewai"


async def handler(values: dict) -> dict:
    topic = values["topic"].strip() or "retrieval"
    scenario = {"turns": [{"content": (
        f"Handbook notes on {topic}: RAG answers only above a retrieval threshold; "
        "MCP exposes tools over stdio; the crew cites both entries.")}]}
    with MockOpenAI(scenario=scenario) as mock:
        crew = build_crew(mock.base_url)
        output = str(await crew.kickoff_async(inputs={"topic": topic}))
    return {"result": f'<p>{ui.badge("crew finished")}</p><pre style="margin-top:12px">{ui.esc(output)}</pre>',
            "note": "Two tasks run in order. The writer receives the researcher's output as context."}


app: FastAPI = weblab.build_app(
    number="08", level="Agentic", title="CrewAI crew",
    summary="A researcher and a writer run sequential tasks over one shared model endpoint. CrewAI runs in its own environment because it pins openai<3.",
    stack=["CrewAI", "roles", "sequential tasks"],
    repo=REPO,
    fields=[{"name": "topic", "label": "Topic", "value": "retrieval", "type": "text"}],
    handler=handler,
    evidence=[("Agents", "researcher + writer"), ("Process", "sequential"), ("Environment", "separate venv"), ("Model", "local endpoint")],
    note="A run takes about twelve seconds. The mock model returns deterministic notes so the crew wiring is testable offline.",
    action="Run two agents", port=8798,
)

if __name__ == "__main__":
    weblab.serve(app, 8798)
