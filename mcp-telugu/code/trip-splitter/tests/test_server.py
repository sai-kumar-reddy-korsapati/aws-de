"""Fast, offline tests: the in-memory client talks to the server object directly (no network, no LLM)."""
import pytest
from fastmcp import Client

from trip_splitter import domain, fx, storage
from trip_splitter.server import mcp


@pytest.fixture(autouse=True)
def temp_db(tmp_path, monkeypatch):
    monkeypatch.setattr(storage, "DB", tmp_path / "trips.db")           # each test gets a fresh database
    monkeypatch.setattr(fx, "convert", lambda amt, src, dst: amt if src == dst else round(amt / 100, 2))


def test_settle_up_is_pure_logic():
    net = {"A": 50.0, "B": -30.0, "C": -20.0}
    assert domain.settle_up(net) == [("B", "A", 30.0), ("C", "A", 20.0)]


async def test_tools_are_listed_with_annotations():
    async with Client(mcp) as c:
        tools = {t.name: t for t in await c.list_tools()}
    assert "delete_expense" in tools
    assert tools["settle_up"].annotations.read_only_hint is True
    assert tools["delete_expense"].annotations.destructive_hint is True


async def test_duplicate_and_currency():
    async with Client(mcp) as c:
        tid = (await c.call_tool("create_trip", {"name": "Goa", "members": ["A", "B"], "base_currency": "EUR"})).data["trip_id"]
        first = await c.call_tool("add_expense", {"trip_id": tid, "description": "Cab", "amount": 4900,
                                                  "paid_by": "A", "currency": "INR"})
        assert first.data["amount"] == 49.0                              # converted by fx (mocked)
        again = await c.call_tool("add_expense", {"trip_id": tid, "description": "Cab", "amount": 4900,
                                                  "paid_by": "A", "currency": "INR"})
        assert again.data["status"] == "duplicate"


async def test_delete_needs_confirmation():
    async def say_no(message, response_type, params, context):
        return {"confirm": False}

    async with Client(mcp, elicitation_handler=say_no) as c:
        tid = (await c.call_tool("create_trip", {"name": "Goa", "members": ["A", "B"]})).data["trip_id"]
        eid = (await c.call_tool("add_expense", {"trip_id": tid, "description": "Food", "amount": 100,
                                                 "paid_by": "A"})).data["expense_id"]
        result = await c.call_tool("delete_expense", {"trip_id": tid, "expense_id": eid})
        assert result.data.startswith("Cancelled")
        assert len((await c.call_tool("list_expenses", {"trip_id": tid})).data) == 1
