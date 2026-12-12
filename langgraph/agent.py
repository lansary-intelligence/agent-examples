"""A LangGraph agent with Lansary's MCP tools (company search, briefs, supplier checks, contract awards).

    pip install langchain-mcp-adapters langgraph "langchain[anthropic]"
    export ANTHROPIC_API_KEY=...            # or any model LangChain supports, via LANSARY_AGENT_MODEL
    export LANSARY_API_KEY=lsk_live_...     # optional: pays paid tools from your free 100 credits a month
    python agent.py "Is Siemens Mobility Limited a safe supplier? Check filing, sanctions and recent awards."

Search and the company brief are free with no key. With LANSARY_API_KEY set, paid tools are paid from it
automatically; without it, a paid tool explains how to get a free key (lansary_get_api_key).
Tested 12 Dec 2026: the client loads all 41 Lansary tools, with and without a key.
"""
import asyncio, os, sys

from langchain_mcp_adapters.client import MultiServerMCPClient
from langgraph.prebuilt import create_react_agent

LANSARY_MCP = "https://mcp.lansary.com/mcp"


async def main(question: str) -> None:
    headers = {"Authorization": "Bearer " + os.environ["LANSARY_API_KEY"]} if os.environ.get("LANSARY_API_KEY") else {}
    client = MultiServerMCPClient({"lansary": {"url": LANSARY_MCP, "transport": "streamable_http", "headers": headers}})
    tools = await client.get_tools()
    print(f"Loaded {len(tools)} Lansary tools", file=sys.stderr)
    if os.environ.get("LIST_TOOLS_ONLY"):
        print("\n".join(sorted(t.name for t in tools)))
        return
    agent = create_react_agent(os.environ.get("LANSARY_AGENT_MODEL", "anthropic:claude-sonnet-5-5"), tools,
                               prompt=open(os.path.join(os.path.dirname(__file__), "..", "prompts", "supplier-due-diligence.md")).read())
    result = await agent.ainvoke({"messages": [{"role": "user", "content": question}]})
    print(result["messages"][-1].content)


if __name__ == "__main__":
    asyncio.run(main(" ".join(sys.argv[1:]) or "Who are Siemens Mobility Limited's recent public-sector buyers?"))
