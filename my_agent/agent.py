from agents import Agent
from my_config.gemini_config import model
from tool.custom_web_search_tool import tavily_search,AppContext

# Define the agent with context and tools    
tavily_agent = Agent[AppContext](
    name="Researcher Assistant",
    instructions=(
        "You are a smart research assistant. Use the tavily_search tool whenever the user asks about"
        "facts, news, or information that requires real-time or verified sources."
        "Always summarize the results clearly and include relevant URLs for reference."
    ),
    model=model,
    tools=[tavily_search],
)