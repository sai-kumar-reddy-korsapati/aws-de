"""SQLite storage for local runs. For a remote deployment, swap this for Postgres."""
import json
import os
import sqlite3
import uuid
from pathlib import Path

from trip_splitter.domain import Expense

DB = Path(os.getenv("TRIP_DB", Path(__file__).resolve().parents[2] / "data" / "trips.db"))


def _conn() -> sqlite3.Connection:
    DB.parent.mkdir(parents=True, exist_ok=True)
    c = sqlite3.connect(DB)
    c.row_factory = sqlite3.Row
    c.execute("CREATE TABLE IF NOT EXISTS trips (id TEXT PRIMARY KEY, name TEXT, currency TEXT, members TEXT)")
    c.execute("CREATE TABLE IF NOT EXISTS expenses (id TEXT PRIMARY KEY, trip_id TEXT, description TEXT,"
              " amount REAL, paid_by TEXT, split_between TEXT, created_on TEXT)")
    return c


def create_trip(name: str, members: list[str], currency: str) -> dict:
    trip = {"trip_id": uuid.uuid4().hex[:8], "name": name, "currency": currency.upper(), "members": members}
    with _conn() as c:
        c.execute("INSERT INTO trips VALUES (?,?,?,?)",
                  (trip["trip_id"], name, trip["currency"], json.dumps(members)))
    return trip


def list_trips() -> list[dict]:
    with _conn() as c:
        rows = c.execute("SELECT * FROM trips").fetchall()
    return [{"trip_id": r["id"], "name": r["name"], "currency": r["currency"],
             "members": json.loads(r["members"])} for r in rows]


def get_trip(trip_id: str) -> dict:
    for t in list_trips():
        if t["trip_id"] == trip_id or t["name"].lower() == trip_id.lower():
            return t
    raise ValueError(f"No trip called {trip_id!r}. Use list_trips to see trip ids.")


def add_member(trip_id: str, name: str) -> dict:
    trip = get_trip(trip_id)
    if name not in trip["members"]:
        trip["members"].append(name)
        with _conn() as c:
            c.execute("UPDATE trips SET members=? WHERE id=?", (json.dumps(trip["members"]), trip["trip_id"]))
    return trip


def save_expense(trip_id: str, e: Expense) -> None:
    with _conn() as c:
        c.execute("INSERT INTO expenses VALUES (?,?,?,?,?,?,?)",
                  (e.id, trip_id, e.description, e.amount, e.paid_by, json.dumps(e.split_between), e.created_on))


def expenses(trip_id: str) -> list[Expense]:
    with _conn() as c:
        rows = c.execute("SELECT * FROM expenses WHERE trip_id=? ORDER BY created_on", (trip_id,)).fetchall()
    return [Expense(r["id"], r["description"], r["amount"], r["paid_by"],
                    json.loads(r["split_between"]), r["created_on"]) for r in rows]


def delete_expense(trip_id: str, expense_id: str) -> bool:
    with _conn() as c:
        cur = c.execute("DELETE FROM expenses WHERE trip_id=? AND id=?", (trip_id, expense_id))
    return cur.rowcount > 0
