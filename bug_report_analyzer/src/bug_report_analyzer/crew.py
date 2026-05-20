from crewai import Agent, Crew, Task, Process
from crewai.project import CrewBase, agent, crew, task

from .tools.custom_tool import StackTraceParserTool


@CrewBase
class BugReportAnalyzerCrew():

    agents_config = "config/agents.yaml"
    tasks_config = "config/tasks.yaml"

    @agent
    def error_classifier(self) -> Agent:
        return Agent(
            config=self.agents_config["error_classifier"],
            verbose=True,
            tools=[StackTraceParserTool()]
        )

    @agent
    def fix_suggester(self) -> Agent:
        return Agent(
            config=self.agents_config["fix_suggester"],
            verbose=True
        )

    @agent
    def prevention_advisor(self) -> Agent:
        return Agent(
            config=self.agents_config["prevention_advisor"],
            verbose=True
        )

    @task
    def classify_bug(self) -> Task:
        return Task(
            config=self.tasks_config["classify_bug"],
            agent=self.error_classifier()
        )

    @task
    def suggest_fixes(self) -> Task:
        return Task(
            config=self.tasks_config["suggest_fixes"],
            agent=self.fix_suggester()
        )

    @task
    def prevention_recommendations(self) -> Task:
        return Task(
            config=self.tasks_config["prevention_recommendations"],
            agent=self.prevention_advisor()
        )

    @crew
    def crew(self) -> Crew:
        return Crew(
            agents=self.agents,
            tasks=self.tasks,
            process=Process.sequential,
            verbose=True
        )