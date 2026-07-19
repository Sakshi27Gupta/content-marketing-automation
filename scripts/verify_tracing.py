"""One-off script: fires a single OpenAI Agents SDK call to verify
traces reach Arize AX. Run with: python scripts/verify_tracing.py
"""

import asyncio

from dotenv import load_dotenv

load_dotenv()

from content_automation.tracing import configure_tracing, flush  # noqa: E402

configure_tracing()

from agents import Agent, Runner  # noqa: E402


async def main():
    agent = Agent(
        name="tracing-verification-agent",
        instructions="Reply with a short one-sentence greeting.",
    )
    result = await Runner.run(agent, "Say hello and confirm you're working.")
    print(result.final_output)
    flush()


if __name__ == "__main__":
    asyncio.run(main())
