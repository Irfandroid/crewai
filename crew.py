"""CrewAI: two roles, sequential tasks, one shared LLM endpoint."""

from __future__ import annotations

import os

from crewai import Agent, Crew, LLM, Process, Task


def build_crew(base_url: str | None = None) -> Crew:
    llm = LLM(
        model=f"openai/{os.environ.get('OPENAI_MODEL', 'gpt-4o-mini')}",
        base_url=base_url or os.environ.get("OPENAI_BASE_URL"),
        api_key=os.environ.get("OPENAI_API_KEY", "labkit-test-key"),
        temperature=0,
    )
    researcher = Agent(
        role="Handbook researcher",
        goal="Find the two most relevant handbook entries.",
        backstory="You read short internal notes and quote entry ids.",
        llm=llm,
        max_iter=2,
        verbose=False,
    )
    writer = Agent(
        role="Brief writer",
        goal="Turn research into a three-sentence brief.",
        backstory="You write plainly and never add facts that are not in the research.",
        llm=llm,
        max_iter=2,
        verbose=False,
    )
    research = Task(
        description="Research {topic} in the lab handbook. List the entry ids you used.",
        expected_output="Two entry ids with one line of evidence each.",
        agent=researcher,
    )
    brief = Task(
        description="Write a brief about {topic} using only the research.",
        expected_output="Three sentences with the cited entry ids.",
        agent=writer,
        context=[research],
    )
    return Crew(agents=[researcher, writer], tasks=[research, brief],
                process=Process.sequential, verbose=False, tracing=False)


def run(topic: str, base_url: str | None = None) -> str:
    crew = build_crew(base_url)
    return str(crew.kickoff(inputs={"topic": topic}))
