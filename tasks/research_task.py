from crewai import Task
from agents.researcher import researcher

research_task = Task(
    description="Research the given topic",
    agent=researcher
)
