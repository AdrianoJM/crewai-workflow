from crewai import Crew
from tasks.research_task import research_task
from tasks.analysis_task import analysis_task
from tasks.writing_task import writing_task

crew = Crew(
    tasks=[research_task, analysis_task, writing_task]
)


def run_workflow(input_query):
    return crew.kickoff(inputs={"topic": input_query})
