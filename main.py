from agents import Runner,set_tracing_disabled
import os
from tool.custom_web_search_tool import AppContext
import asyncio
from tavily import TavilyClient
from my_agent.agent import tavily_agent

# Disable tracing for cleaner output
set_tracing_disabled(True)

# Initialize AppContext with Tavily client
api_key = os.environ.get("TAVILY_API_KEY")

# Make sure the API key is provided
ctx = AppContext(tavily=TavilyClient(api_key=api_key))

# Run the agent with user input
async def run_agent():
    
    while True:
        user_input = input("Enter your search query: ")
        
        if user_input.lower() == "exit":
            print("👋 Exiting....")
            break
    
        try:
            result = await Runner.run(
                tavily_agent,
                user_input,
                context=ctx,
            )
            
            print("📋 Result:")
            print(result.final_output)

        except Exception as e:
            print(f"❌ Agent execution error: {e}")

# Run the async functiona
result = asyncio.run(run_agent())