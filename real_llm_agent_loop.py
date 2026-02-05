"""Real LLM Agent Loop"""
import os
from typing import List, Dict, Callable, Literal
from openai import OpenAI
from dotenv import load_dotenv
from pydantic import BaseModel

load_dotenv('./.env')

print(os.getenv("OPENAI_API_KEY"))

client = OpenAI(
    base_url="https://openrouter.ai/api/v1",
    api_key=os.getenv("OPENAI_API_KEY")
)


def search_flights(destination: str) -> str:
    """Simulates Searching for flights"""
    return f"Flight options found for {destination}: Delta(300)"


def search_hotels(destination: str) -> str:
    """Simulates Searching for hotels"""
    return f"Hotel options found for {destination}: Hilton(200)"


def search_attractions(destination: str) -> str:
    """Simulates Searching for attractions"""
    return f"Attraction options found for {destination}: Eiffel Tower(100)"


TOOLS_REGISTRY = {
    "search_flights": search_flights,
    "search_hotels": search_hotels,
    "search_attractions": search_attractions
}


class Step(BaseModel):
    """A single step in the plan"""
    step: int
    tool: Literal["search_flights", "search_hotels", "search_attractions"]
    args: List[str]
    reasoning: str


class Plan(BaseModel):
    """A plan containing multiple steps"""
    steps: List[Step]


class LLMPlanner:
    """LLM Planner class"""

    def __init__(self, tool_registry: Dict[str, Callable]):
        self.tool_names = ", ".join(tool_registry.keys())

    def create_plan(self, objective: str) -> List[Dict]:
        """Creates a plan based on the objective"""
        print(f"🧠 [Planner] Sending objective to LLM: '{objective}'...")

        system_prompt = f"""
        You are an autonomous agent planner.
        Your goal is to break down a user objective into a sequential list of steps.

        AVAILABLE TOOLS:
        {self.tool_names}

        RULES:
        1. You must only use the tools listed above.
        2. Create a sequential plan to accomplish the objective.
        """

        user_prompt = f"Objective: {objective}"

        try:
            response = client.chat.completions.create(
                model="nvidia/nemotron-3-nano-30b-a3b:free",
                messages=[
                    {"role": "system", "content": system_prompt},
                    {"role": "user", "content": user_prompt}
                ],
                response_format={
                    "type": "json_schema",
                    "json_schema": {
                        "name": "plan",
                        "strict": True,
                        "schema": Plan.model_json_schema()
                    }
                }
            )

            content = response.choices[0].message.content
            if not content:
                print("❌ [Planner] No content received from LLM")
                return []

            plan = Plan.model_validate_json(content)
            print(f"🧠 [Planner] Received plan with {len(plan.steps)} steps")
            return [step.model_dump() for step in plan.steps]
        except Exception as e:
            print(f"❌ [Planner] Error: {e}")
            return []


class LLMAgent:
    """LLM Agent class"""

    def __init__(self, _planner: LLMPlanner, _tools_registry: Dict[str, Callable]):
        self.planner = _planner
        self.tools = _tools_registry
        self.memory = []

    def execute(self, objective: str):
        """Executes the plan"""
        print(f"🧠 [Agent] Received objective: '{objective}'")
        plan = self.planner.create_plan(objective)
        print('------------')
        print(plan)
        print('------------')
        if not plan:
            print("❌ Agent failed to generate the plan. Task unclear")
            return

        print(f"🧠 [Agent] Generated plan with {len(plan)} steps")

        for step in plan:
            tool_name = step.get("tool")
            args = step.get("args")
            reasoning = step.get("reasoning")

            print(f"\n🔹 Step {step['step']}: {reasoning}")
            print(f"   👉 Action: Calling {tool_name} with {args}")

            if tool_name not in self.tools:
                print(f"❌ Unknown tool {tool_name}")
                continue

            tool = self.tools[tool_name]
            print(f"\n Executing {tool_name} with args {args}")

            try:
                result = tool(args)
                print(f"✅ Tool result: {result}")
                self.memory.append(
                    {"step": step['step'], "action": tool_name, "result": result})
                print(f"observation {result}")
            except Exception as e:
                print(f"❌ Tool failed: {e}")

        print("\n" + "=" * 50)
        print("✅ Agent completed all steps")
        print("=" * 50)


if __name__ == "__main__":
    planner = LLMPlanner(tool_registry=TOOLS_REGISTRY)
    agent = LLMAgent(_planner=planner, _tools_registry=TOOLS_REGISTRY)
    USER_INSTRUCTION = "Plan a trip to Paris"
    agent.execute(USER_INSTRUCTION)
