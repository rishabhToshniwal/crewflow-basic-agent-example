#!/usr/bin/env python
# import test_flow.proxy_patch  # uncomment if behind corp proxy (disables SSL verify)
from pathlib import Path

from pydantic import BaseModel

from crewai.flow import Flow, listen, router, start

from test_flow.crews.poet.poet import Poet
from test_flow.crews.poetry_judge.poetry_judge import PoetryJudge



class PoetState(BaseModel):
    topic: str = ""
    poem: str = ""
    judgment: str = ""
    feedback: str = ""
    trials: int = 0


class PoetFlow(Flow[PoetState]):

    # "retry" makes this start re-runnable, which restarts the write/judge cycle
    @start("retry")
    def start_poem_flow(self, crewai_trigger_payload: dict = None):
        if crewai_trigger_payload:
            self.state.topic = crewai_trigger_payload.get("topic", self.state.topic)
            print(f"Using trigger payload: {crewai_trigger_payload}")

        if not self.state.topic:
            self.state.topic = "Corporate World"

        if self.state.trials:
            print(f"Rewriting Poem (attempt {self.state.trials + 1})")
        else:
            print("Writing Poem")

        print(f"Topic: {self.state.topic}")

    @listen(start_poem_flow)
    def write_content(self):
        print(f"Generating Poem on: {self.state.topic}")
        result = (
            Poet()
            .crew()
            .kickoff(inputs={"topic": self.state.topic, "poem": self.state.poem, "feedback": self.state.feedback})
        )

        print("Poem generated")
        self.state.poem = result.raw

    @listen(write_content)
    def judge_poem(self):
        print("Judging Poem")
        result = (
            PoetryJudge()
            .crew()
            .kickoff(inputs={"topic": self.state.topic, "poem": self.state.poem})
        )
        print("Poem judged")
        self.state.judgment = result.pydantic.judgment
        self.state.feedback = result.pydantic.feedback
        self.state.trials += 1

    @router(judge_poem)
    def decision_maker(self):
        print("Making Decision")
        if self.state.judgment == "Approved" or self.state.trials >= 2:
            return "approved"
        print("Poem Disapproved — retrying")
        return "retry"

    @listen("approved")
    def finish(self):
        print("Poem Approved")
        print(f"Final poem:\n{self.state.poem}")
        print(f"Feedback: {self.state.feedback}")
        print(f"Trials: {self.state.trials}")


def kickoff():
    poet_flow = PoetFlow()
    input_topic = input("Enter a topic for the poem: ")
    poet_flow.kickoff(inputs={"topic": input_topic})


def plot():
    poet_flow = PoetFlow()
    poet_flow.plot()


def run_with_trigger():
    """
    Run the flow with trigger payload.
    """
    import json
    import sys

    # Get trigger payload from command line argument
    if len(sys.argv) < 2:
        raise Exception("No trigger payload provided. Please provide JSON payload as argument.")

    try:
        trigger_payload = json.loads(sys.argv[1])
    except json.JSONDecodeError:
        raise Exception("Invalid JSON payload provided as argument")

    # Create flow and kickoff with trigger payload
    # The @start() methods will automatically receive crewai_trigger_payload parameter
    poet_flow = PoetFlow()

    try:
        result = poet_flow.kickoff({"crewai_trigger_payload": trigger_payload})
        return result
    except Exception as e:
        raise Exception(f"An error occurred while running the flow with trigger: {e}")


if __name__ == "__main__":
    kickoff()
