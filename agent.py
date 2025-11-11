from google.adk.agents.llm_agent import Agent

def google_search(query: str) -> str:
    # Placeholder implementation for Google Search tool
    return f"Search results for '{query}'"

root_agent = Agent(
    name="helpful_assistant",
    model="gemini-2.5-flash-lite",
    description="A simple agent that can answer general questions.",
    instruction="You are a helpful assistant. Use Google Search for current info or if unsure.",
    tools=[google_search],
)