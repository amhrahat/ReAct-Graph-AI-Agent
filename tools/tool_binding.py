import os
from dotenv import load_dotenv
from tools.tool_building.arxiv import arxiv_tool
from tools.tool_building.clock import get_system_time
from tools.tool_building.duck import duckduckgo_tool
from tools.tool_building.wiki import wiki_tool

load_dotenv()

# Only load the client in use, so running Ollama does not need a Gemini key
if os.getenv("LLM_PROVIDER", "ollama") == "gemini":
    from llms.gemini_client import llm
else:
    from llms.ollama_client import llm

tools = [
    arxiv_tool,
    duckduckgo_tool,
    wiki_tool,
    get_system_time 
]

llm_with_tools = llm.bind_tools(tools)