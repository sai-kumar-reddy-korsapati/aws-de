"""Your own agent: Claude decides, the MCP server executes. Works with any MCP server and any tool-calling LLM."""
import asyncio
import json
import os

import anthropic
from fastmcp import Client

MCP_URL = os.getenv("MCP_URL", "http://127.0.0.1:8000/mcp")
MODEL = "claude-sonnet-5-5"


async def run_agent(question: str, llm=None) -> str:
    llm = llm or anthropic.AsyncAnthropic()                 # reads ANTHROPIC_API_KEY
    async with Client(MCP_URL, auth=os.getenv("MCP_TOKEN")) as mcp:
        # 1. Discover tools and translate MCP tool definitions into the LLM's tool format.
        tools = [{"name": t.name, "description": t.description or "", "input_schema": t.input_schema}
                 for t in await mcp.list_tools()]
        messages = [{"role": "user", "content": question}]
        for _ in range(10):                                  # hard cap on agent steps
            # 2. The LLM decides: answer, or call tools.
            reply = await llm.messages.create(model=MODEL, max_tokens=1024, tools=tools, messages=messages)
            messages.append({"role": "assistant", "content": reply.content})
            if reply.stop_reason != "tool_use":
                return "".join(b.text for b in reply.content if b.type == "text")
            # 3. Plain code executes: run each requested tool on the MCP server, return the results.
            results = []
            for block in reply.content:
                if block.type == "tool_use":
                    out = await mcp.call_tool(block.name, block.input, raise_on_error=False)
                    text = "\n".join(c.text for c in out.content if getattr(c, "text", None))
                    results.append({"type": "tool_result", "tool_use_id": block.id,
                                    "content": text, "is_error": out.is_error})
            messages.append({"role": "user", "content": results})
        return "Stopped: too many steps."


if __name__ == "__main__":
    print(asyncio.run(run_agent("Create a Goa trip for Balaji and Gautam in INR, add a 2000 dinner Balaji paid, "
                                "then tell me who owes whom.")))
