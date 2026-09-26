from crewai import Task
from agents.analyst import analyst

analysis_task = Task(
    description="Analyze findings",
    agent=analyst
)
