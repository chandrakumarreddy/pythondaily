"""Stateful Agent"""

import os
import json
from openai import OpenAI
from openai.types.chat import ChatCompletionMessageParam
from dotenv import load_dotenv


load_dotenv('./.env')

client = OpenAI(
    base_url="https://openrouter.ai/api/v1",
    api_key=os.getenv("OPENAI_API_KEY")
)


def get_flight_price(destination: str) -> str:
    """Get flight price for a destination"""
    print(f"   ✈️ Searching flights for {destination}...")
    if "Paris" in destination:
        return "Flight Cost: $500"
    if "London" in destination:
        return "Flight Cost: $400"
    return "Flight Cost: $1000"


def get_hotel_price(destination: str) -> str:
    """Get hotel price for a destination"""
    print(f"   🏨 Searching hotels in {destination}...")
    if "Paris" in destination:
        return "Hotel Cost: $300"
    return "Hotel Cost: $200"


def calculator(expression: str) -> str:
    """Evaluates a math expression (e.g., '500 + 300')"""
    print(f"   🧮 Calculating: {expression}")
    try:
        # Safety warning: eval() is risky in production! Use specific math libraries instead.
        return str(eval(expression))
    except:
        return "Error"


TOOLS_REGISTRY = {
    "get_flight_price": get_flight_price,
    "get_hotel_price": get_hotel_price,
    "calculator": calculator
}


class SimpleAgent:
    """Simple agent"""

    def __init__(self):
        self.messages: list[ChatCompletionMessageParam] = [
            {"role": "system", "content": """
            You are a helpful assistant with access to these tools:
            1. get_flight_price(destination: str) -> str
            2. get_hotel_price(destination: str) -> str
            3. calculator(expression: str) -> str

            PROTOCOL:
            - When you need to use a tool, output valid JSON: {"tool": "tool_name", "args": ["arg1"]}
            - ONLY output {"final_answer": "your response"} when you have COMPLETELY answered the user's question
            - You MUST call ALL necessary tools before providing a final answer
            - For multi-step questions (like calculating totals), call each tool sequentially, then the calculator
            - You MUST look at the "previous tool outputs" in the conversation history to make decisions
            - DO NOT rush to a final answer - gather all information first
            """}
        ]

    def run(self, user_inpui: str):
        """Run the agent"""
        self.messages.append({"role": "user", "content": user_inpui})

        current_iteration = 0
        max_iterations = 5

        while current_iteration < max_iterations:
            current_iteration += 1
            print(f"Iteration: {current_iteration}", self.messages)

            try:
                response = client.chat.completions.create(
                    model="nvidia/nemotron-3-nano-30b-a3b:free",
                    messages=self.messages,
                    response_format={"type": "json_object"}
                )

                message = response.choices[0].message
                # Try content first, fall back to reasoning field (provider-specific)
                content = message.content or getattr(
                    message, "reasoning", None)

                if not content:
                    print("❌ No content received from LLM")
                    break

                thoughts_data = json.loads(content)

                if "final_answer" in thoughts_data:
                    print(f"✅ Final Answer: {thoughts_data['final_answer']}")
                    break
                elif "tool" in thoughts_data and "args" in thoughts_data:
                    tool_name = thoughts_data["tool"]
                    args = thoughts_data["args"]

                    if tool_name in TOOLS_REGISTRY:
                        tool = TOOLS_REGISTRY[tool_name]
                        result = tool(*args)
                    else:
                        result = f"Unknown tool: {tool_name}"

                    self.messages.append(
                        {"role": "assistant", "content": content})
                    self.messages.append(
                        {"role": "user", "content": f"Tool Output: {result}"})

                else:
                    print(f"⚠️ Unexpected response format: {thoughts_data}")
                    break

            except Exception as e:
                print(f"❌ Error: {e}")
                break
        else:
            print("❌ Max steps reached without getting a final answer")


if __name__ == "__main__":
    agent = SimpleAgent()
    agent.run("What is the total cost of a flight and hotel in Paris?")
