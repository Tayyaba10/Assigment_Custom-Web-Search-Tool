from agents import FunctionTool, RunContextWrapper
import json
from dataclasses import dataclass
from tavily import TavilyClient

@dataclass
class AppContext:
    tavily: TavilyClient


# Tavily Search Tool (Manual)

async def run_tavily(ctx: RunContextWrapper[AppContext], args_json: str) -> str:
    """Actually calls Tavily API"""
    
    try:
        data = json.loads(args_json)
        query = data["query"]
        max_results = data.get("max_results", 5)

        print(f"🔍 Searching for: {query}")
        
        result = ctx.context.tavily.search(query)
        response = result.get("results", [])[:max_results]

        out = {
            "query": result.get("query", query),
            "answer": result.get("answer"),
            "results": [{
                "title": r.get("title"),
                "url": r.get("url"),
                "snippet": r.get("content"),
                "score": r.get("score"),
            }
            for r in response
            ],
            }
        return json.dumps(out, ensure_ascii=False)
    
    except Exception as e:
        print(f"❌ Tavily search error: {e}")

tavily_search = FunctionTool(
    name="tavily_search",
    description="""A powerful web search tool that fetches the latest, real-time 
    information from the internet and provides concise answers with supporting links.
    """,
    params_json_schema={
        "type": "object",
        "properties": {
            "query": {"type": "string", "description": "The exact question or topic to search for"},
            "max_results": {"type": "integer", "description": "The maximum number of top search results to include"},
            },
            "required": ["query"],
        },
    on_invoke_tool=run_tavily,
)