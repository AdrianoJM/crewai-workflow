from crewai import Task
from agents.writer import writer

writing_task = Task(
    description="Write final report",
    agent=writer
)
