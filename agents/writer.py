from crewai import Agent

writer = Agent(
    role="Writer",
    goal="Generate clear reports",
    backstory="Expert content creator"
)
