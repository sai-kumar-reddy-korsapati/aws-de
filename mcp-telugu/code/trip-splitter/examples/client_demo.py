"""Talk to the deployed Trip Splitter from your own Python code (no LLM involved)."""
import asyncio
import os

from fastmcp import Client

URL = os.getenv("MCP_URL", "http://127.0.0.1:8000/mcp")


async def confirm(message, response_type, params, context):
    """Called when the server needs the user's input (elicitation via an input_required result)."""
    print(f"  [server asks] {message} -> yes")
    return {"confirm": True}  # matches the server's requested_schema


async def main():
    async with Client(URL, elicitation_handler=confirm, auth=os.getenv("MCP_TOKEN")) as c:
        print("tools:", [t.name for t in await c.list_tools()])
        trip = (await c.call_tool("create_trip", {"name": "Rotterdam", "members": ["Balaji", "Mayuri", "Aravind"],
                                                   "base_currency": "EUR"})).data
        tid = trip["trip_id"]
        await c.call_tool("add_expense", {"trip_id": tid, "description": "Dinner", "amount": 120, "paid_by": "Balaji"})
        dup = await c.call_tool("add_expense", {"trip_id": tid, "description": "Dinner", "amount": 120, "paid_by": "Balaji"})
        print("duplicate check:", dup.data["status"])
        cab = (await c.call_tool("add_expense", {"trip_id": tid, "description": "Cab", "amount": 30,
                                                 "paid_by": "Mayuri"})).data
        print("settle up:", (await c.call_tool("settle_up", {"trip_id": tid})).data)
        print("delete:", (await c.call_tool("delete_expense", {"trip_id": tid, "expense_id": cab["expense_id"]})).data)
        ledger = await c.read_resource(f"trip://{tid}/ledger")
        print(ledger[0].text)


asyncio.run(main())
