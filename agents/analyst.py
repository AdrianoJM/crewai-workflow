from crewai import Agent

analyst = Agent(
    role="Analyst",
    goal="Analyze and extract insights",
    backstory="Expert in data analysis"
)
