from crewai import Agent, Crew, Process, Task
from crewai.project import CrewBase, agent, crew, task

@CrewBase
class Tripper():
    """Tripper crew"""

    agents_config = 'config/agents.yaml'
    tasks_config = 'config/tasks.yaml'

    @agent
    def trip_recommender(self) -> Agent:
        return Agent(
            config=self.agents_config['trip_recommender'],
            verbose=True
        )

    @agent
    def trip_planner(self) -> Agent:
        return Agent(
            config=self.agents_config['trip_planner'], 
            verbose=True
        )

    @task
    def recommend_one_destination(self) -> Task:
        return Task(
            config=self.tasks_config['recommend_one_destination']
        )

    @task
    def planning_task(self) -> Task:
        return Task(
            config=self.tasks_config['planning_task']
        )

    @crew
    def crew(self) -> Crew:
        """Creates the Tripper crew"""

        manager = Agent(
            config=self.agents_config['manager'],
            allow_delegation=True
        )

        return Crew(
            agents=self.agents,
            tasks=self.tasks, 
            process=Process.hierarchical,
            verbose=True,
            manager_agent=manager,
            memory=False
        )
