from enum import Enum
from dataclasses import dataclass, field
from typing import List, Literal

Decision = Literal["plan", "execute", "finish"]

@dataclass
class WorldviewState:
    user_message: str
    decision: Decision = "plan"
    plan_steps: List[str] = field(default_factory=list)
    execution_log: List[str] = field(default_factory=list)

def llm_decide(state: WorldviewState) -> Decision:
    """
    This stands in for the LLM.
    In reality, this would be a prompt + completion.
    """
    if state.decision == "plan":
        state.plan_steps.append("add 'go to the gym' task")
        return "execute"

    if state.decision == "execute":
        state.execution_log.append("task added successfully")
        return "finish"

    return "finish"

def reflective_loop(state: WorldviewState):
    print("Starting reflective loop\n")

    while True:
        print(f"Decision: {state.decision}")
        new_decision = llm_decide(state)
        state.decision = new_decision

        print("Plan:", state.plan_steps)
        print("Log:", state.execution_log)
        print("")

        if state.decision == "finish":
            print("Loop finished.")
            break

if __name__ == "__main__":
    worldview = WorldviewState(
        user_message="add go to the gym into my tasks"
    )
    reflective_loop(worldview)
