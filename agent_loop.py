"""Simple agent loop"""

import time
from typing import List, Dict, Callable


# Tool belt

def search_flights(destination: str) -> str:
    """Simulates Searching for flights"""
    return f"Flight options found for {destination}: Delta(300)"


def search_hotels(destination: str) -> str:
    """Simulates Searching for hotels"""
    return f"Hotel options found for {destination}: Hilton(200)"


def search_attractions(destination: str) -> str:
    """Simulates Searching for attractions"""
    return f"Attraction options found for {destination}: Eiffel Tower(100)"


def calcultate_budget(flight_cost: int, hotel_cost: int, attractions_cost: int) -> str:
    """Simulates Calculating budget"""
    total = flight_cost + hotel_cost + attractions_cost
    return f"Budget calculated: {total}"


TOOLS_REGISTRY = {
    "search_flights": search_flights,
    "search_hotels": search_hotels,
    "search_attractions": search_attractions,
    "calcultate_budget": calcultate_budget
}


class Planner:
    """Creates a plan based on the objective"""

    def create_plan(self, objective: str) -> List[Dict]:
        """Creates a plan based on the objective"""
        print(f"Planner Analyzing Objective {objective}")
        time.sleep(1)

        if 'travel' in objective or 'trip' in objective:
            destination = objective.split(
                " to ")[-1] if ' to ' in objective else 'Destination'
            return [{"step": 1, "tool": "search_flights", "args": {"destination": destination}, "reasoning": "Need to find flights first"},
                    {"step": 2, "tool": "search_hotels", "args": {
                        "destination": destination}, "reasoning": "Need to find hotels next"},
                    {"step": 3, "tool": "search_attractions", "args": {
                        "destination": destination}, "reasoning": "Need to find attractions next"},
                    {"step": 4, "tool": "calcultate_budget", "args": {"flight_cost": 1000, "hotel_cost": 2000, "attractions_cost": 3000}, "reasoning": "Need to calculate budget next"}]
        else:
            return []


class Agent:
    """Agent class"""

    def __init__(self, planner: Planner, tools_registry: Dict):
        self.planner = planner
        self.tools = tools_registry
        self.memory = []

    def execute(self, objective: str):
        """Executes the plan"""
        print(f"Agent Received objective {objective}")
        time.sleep(1)
        plan = self.planner.create_plan(objective)

        if not plan:
            print("❌ Agent failed to generate the plan. Task unclear")
            return

        print(f"Agent generated plan with {len(plan)} steps")
        time.sleep(1)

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
            time.sleep(1)

            try:
                result = tool(**(args or {}))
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
    planner = Planner()
    agent = Agent(planner=planner, tools_registry=TOOLS_REGISTRY)
    USER_INSTRUCTION = "Plan a trip to Paris"
    agent.execute(USER_INSTRUCTION)
