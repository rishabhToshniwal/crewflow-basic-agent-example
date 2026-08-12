from crewai import Agent, Crew, Process, Task
from crewai.project import CrewBase, agent, crew, task
from crewai.agents.agent_builder.base_agent import BaseAgent
from pydantic import BaseModel, Field

class PoetryJudgeState(BaseModel):
    topic: str = Field(description="The topic of the poem")
    feedback: str = Field(description="The feedback/reasoning for the judgment on the poetry")
    judgment: str = Field(description="The judgment on the poetry. You must only reply as Approved or Disapproved.")

@CrewBase
class PoetryJudge():
    """PoetryJudge crew"""

    agents: list[BaseAgent]
    tasks: list[Task]
   
    @agent
    def poet_judge(self) -> Agent:
        return Agent(
            config=self.agents_config['poet_judge'], # type: ignore[index]
            verbose=True
        )

    @task
    def judge_poetry_task(self) -> Task:
        return Task(
            config=self.tasks_config['judge_poetry_task'], # type: ignore[index]
            output_pydantic=PoetryJudgeState,
        )

    @crew
    def crew(self) -> Crew:
        """Creates the PoetryJudge crew"""
        # To learn how to add knowledge sources to your crew, check out the documentation:
        # https://docs.crewai.com/concepts/knowledge#what-is-knowledge

        return Crew(
            agents=self.agents, # Automatically created by the @agent decorator
            tasks=self.tasks, # Automatically created by the @task decorator
            process=Process.sequential,
            verbose=True,
            # process=Process.hierarchical, # In case you wanna use that instead https://docs.crewai.com/how-to/Hierarchical/
        )
