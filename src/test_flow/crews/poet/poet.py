from crewai import Agent, Crew, Process, Task
from crewai.project import CrewBase, agent, crew, task
from crewai.agents.agent_builder.base_agent import BaseAgent
from test_flow.tools.write_poem_tool import write_poem_file

@CrewBase
class Poet():
    """Poet crew"""

    agents: list[BaseAgent]
    tasks: list[Task]
  
    @agent
    def poet(self) -> Agent:
        return Agent(
            config=self.agents_config['poet'], 
            verbose=True,
            tools=[write_poem_file]
        )
   
    @task
    def recite_poem_task(self) -> Task:
        return Task(
            config=self.tasks_config['recite_poem_task'], 
        )

    @crew
    def crew(self) -> Crew:
        """Creates the Poet crew"""
        # To learn how to add knowledge sources to your crew, check out the documentation:
        # https://docs.crewai.com/concepts/knowledge#what-is-knowledge

        return Crew(
            agents=self.agents, # Automatically created by the @agent decorator
            tasks=self.tasks, # Automatically created by the @task decorator
            process=Process.sequential,
            verbose=True,
            # process=Process.hierarchical, # In case you wanna use that instead https://docs.crewai.com/how-to/Hierarchical/
        )
