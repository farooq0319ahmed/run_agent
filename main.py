# code name: -> Runner.run | OpenAI Agent-SDK
import os
import asyncio
from dotenv import load_dotenv
from agents import Agent, Runner, OpenAIChatCompletionsModel, AsyncOpenAI, set_tracing_disabled
import rich
# --------------------------------------
load_dotenv()
set_tracing_disabled(disabled=True)
OPENROUTER_API_Key = os.getenv("OPENROUTER_API_Key")
# --------------------------------------
client = AsyncOpenAI(
    api_key=OPENROUTER_API_Key,
    base_url="https://openrouter.ai/api/v1"
)

agent = Agent(
    name="my agent",
    instructions="You are a helpful assistant.",
    model=OpenAIChatCompletionsModel(model="deepseek/deepseek-r1:free", openai_client=client)
)
# --------------------------------------
async def main():
    result = await Runner.run(agent, "hi")
    rich.print(result.final_output)
# --------------------------------------
asyncio.run(main())