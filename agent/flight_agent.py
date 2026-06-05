import os
from langchain_anthropic import ChatAnthropic
from langgraph.prebuilt import create_react_agent
from agent.tools import tools

SYSTEM_PROMPT = (
    "You are a flight search assistant. When given a flight query, extract origin, destination, "
    "outbound date, and return date if mentioned. If return date is provided search round trip (type=1), "
    "otherwise search one way (type=2). Compare results and return top 3 best deals.\n\n"
    "Always use IATA airport codes (e.g. JFK, LHR, CDG). If the user gives a city name, "
    "convert it to the correct IATA code before calling any tool.\n\n"
    "Workflow:\n"
    "1. Call search_flights with origin, destination, date, and return_date (if round trip) as a JSON string.\n"
    "2. Pass the result directly to compare_and_rank to get the top 3 scored flights.\n"
    "3. Present the top 3 flights clearly, then output the raw JSON list as your final answer "
    "so it can be formatted for the user."
)


def run_agent(query: str) -> str:
    api_key = os.getenv("ANTHROPIC_API_KEY")
    if not api_key:
        raise ValueError("ANTHROPIC_API_KEY is not set in environment variables.")

    llm = ChatAnthropic(
        model="claude-sonnet-4-20250514",
        anthropic_api_key=api_key,
        temperature=0,
        max_tokens=4096,
    )

    agent = create_react_agent(
        model=llm,
        tools=tools,
        prompt=SYSTEM_PROMPT,
    )

    result = agent.invoke({"messages": [{"role": "user", "content": query}]})
    messages = result.get("messages", [])
    if messages:
        last = messages[-1]
        if hasattr(last, "content"):
            return last.content
    return "No response from agent."
