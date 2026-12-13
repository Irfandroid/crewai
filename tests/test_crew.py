import pytest

pytest.importorskip("crewai")

from labkit.mock_openai import MockOpenAI
from crew import build_crew, run


def test_crew_runs_two_tasks_against_a_local_endpoint():
    scenario = {"turns": [{"content": "Handbook entries: rag, mcp. Evidence: retrieval threshold."}]}
    with MockOpenAI(scenario=scenario) as mock:
        crew = build_crew(mock.base_url)
        assert [agent.role for agent in crew.agents] == ["Handbook researcher", "Brief writer"]
        output = str(crew.kickoff(inputs={"topic": "retrieval"}))
    assert output.strip()


def test_run_helper_returns_text():
    with MockOpenAI(scenario={"turns": [{"content": "A short brief."}]}) as mock:
        assert "A short brief." in run("rag", mock.base_url)
