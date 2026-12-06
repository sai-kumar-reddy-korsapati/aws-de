"""The only MCP file: exposes domain/fx/storage as tools, resources and prompts."""
import os
import uuid

import mcp.types as mcp_types
from fastmcp import Context, FastMCP
from fastmcp.server.auth import require_scopes

from trip_splitter import domain, fx, storage

def build_auth():
    """Remote deployments validate OAuth access tokens (JWTs) issued by your identity provider
    (Cognito, Auth0, Okta...). Locally over STDIO there is no auth: credentials come from the environment."""
    if not os.getenv("JWKS_URI") and not os.getenv("JWT_PUBLIC_KEY"):
        return None
    from fastmcp.server.auth import RemoteAuthProvider
    from fastmcp.server.auth.providers.jwt import JWTVerifier
    verifier = JWTVerifier(
        jwks_uri=os.getenv("JWKS_URI"),            # e.g. Cognito: https://cognito-idp.<region>.amazonaws.com/<pool>/.well-known/jwks.json
        public_key=os.getenv("JWT_PUBLIC_KEY"),    # or a PEM key (handy for tests)
        issuer=os.environ["JWT_ISSUER"],
        audience=os.environ["JWT_AUDIENCE"],       # MUST be this server: tokens minted for any other API are rejected
    )
    # Publishes /.well-known/oauth-protected-resource (RFC 9728) and points clients at the authorization server.
    return RemoteAuthProvider(
        token_verifier=verifier,
        authorization_servers=[os.environ["JWT_ISSUER"]],
        base_url=os.environ["PUBLIC_URL"],
        scopes_supported=["trips:read", "trips:write"],
    )


mcp = FastMCP(
    "trip-splitter",
    instructions="Split trip expenses between friends. All money maths is done by the tools, never guess numbers.",
    version="0.2.0",
    auth=(AUTH := build_auth()),
)
READ = {"readOnlyHint": True, "openWorldHint": False}
# With auth on, destructive tools need the trips:write scope (and are hidden from tokens without it).
WRITE = require_scopes("trips:write") if AUTH else None


# ------------------------------ TOOLS (the LLM picks) ------------------------------
@mcp.tool
def create_trip(name: str, members: list[str], base_currency: str = "INR") -> dict:
    """Create a trip. base_currency is an ISO code such as INR or EUR (infer it from the destination)."""
    return storage.create_trip(name, members, base_currency)


@mcp.tool(annotations=READ)
def list_trips() -> list[dict]:
    """List all trips with their ids, currency and members."""
    return storage.list_trips()


@mcp.tool
def add_member(trip_id: str, name: str) -> dict:
    """Add a person to an existing trip."""
    return storage.add_member(trip_id, name)


@mcp.tool(annotations={"idempotentHint": False, "openWorldHint": True})
def add_expense(trip_id: str, description: str, amount: float, paid_by: str,
                currency: str | None = None, split_between: list[str] | None = None) -> dict:
    """Add an expense. Converts the currency to the trip's base currency and refuses duplicates.
    split_between defaults to everyone on the trip."""
    trip = storage.get_trip(trip_id)
    amt = fx.convert(amount, currency or trip["currency"], trip["currency"])
    if domain.is_duplicate(storage.expenses(trip["trip_id"]), description, amt, paid_by):
        return {"status": "duplicate", "message": f"{description} {amt} paid by {paid_by} already exists."}
    people = split_between or trip["members"]
    e = domain.Expense(uuid.uuid4().hex[:8], description, amt, paid_by, people)
    storage.save_expense(trip["trip_id"], e)
    return {"status": "added", "expense_id": e.id, "amount": amt, "currency": trip["currency"],
            "shares": domain.split_equally(amt, people)}


@mcp.tool(annotations=READ)
def list_expenses(trip_id: str) -> list[dict]:
    """List every expense on a trip."""
    trip = storage.get_trip(trip_id)
    return [vars(e) for e in storage.expenses(trip["trip_id"])]


@mcp.tool(annotations=READ)
def get_balances(trip_id: str) -> dict:
    """Net balance per person: positive means they should receive money."""
    trip = storage.get_trip(trip_id)
    return domain.balances(trip["members"], storage.expenses(trip["trip_id"]))


@mcp.tool(annotations=READ)
def settle_up(trip_id: str) -> list[dict]:
    """The fewest payments that settle the trip: who pays whom and how much."""
    trip = storage.get_trip(trip_id)
    net = domain.balances(trip["members"], storage.expenses(trip["trip_id"]))
    return [{"from": a, "to": b, "amount": amt, "currency": trip["currency"]}
            for a, b, amt in domain.settle_up(net)]


@mcp.tool(annotations={"destructiveHint": True}, auth=WRITE)
def delete_expense(trip_id: str, expense_id: str, ctx: Context) -> str:
    """Delete an expense. Always asks the user to confirm first."""
    trip = storage.get_trip(trip_id)
    answers = ctx.input_responses            # None on the first call
    if not answers or "confirm" not in answers:
        # Stateless elicitation (2026-07-28, multi round-trip): ask, and let the client retry with the answer.
        return mcp_types.InputRequiredResult(input_requests={
            "confirm": mcp_types.ElicitRequest(params=mcp_types.ElicitRequestFormParams(
                message=f"Delete expense {expense_id} from {trip['name']}? This cannot be undone.",
                requested_schema={"type": "object", "properties": {"confirm": {"type": "boolean"}},
                                  "required": ["confirm"]},
            ))
        })
    answer = answers["confirm"]
    if answer.action != "accept" or not (answer.content or {}).get("confirm"):
        return "Cancelled. Nothing was deleted."
    ok = storage.delete_expense(trip["trip_id"], expense_id)
    return "Deleted." if ok else f"No expense {expense_id} on this trip."


# --------------------------- RESOURCES (read-only context) --------------------------
@mcp.resource("trip://{trip_id}/ledger")
def trip_ledger(trip_id: str) -> str:
    """Every expense on the trip as plain text."""
    trip = storage.get_trip(trip_id)
    lines = [f"{e.created_on}  {e.description:<20} {e.amount:>10.2f} {trip['currency']}  paid by {e.paid_by}"
             for e in storage.expenses(trip["trip_id"])]
    return "\n".join([f"Ledger for {trip['name']}"] + lines)


@mcp.resource("trip://{trip_id}/members")
def trip_members(trip_id: str) -> list[str]:
    """The people on the trip."""
    return storage.get_trip(trip_id)["members"]


# ----------------------------- PROMPTS (the user picks) -----------------------------
@mcp.prompt
def settle_up_message(trip_id: str) -> str:
    """Draft a WhatsApp settle-up message."""
    return (f"Call the settle_up tool for trip {trip_id}. Then write a short, friendly WhatsApp message "
            "to the group listing exactly those payments. Do not change any amounts.")


@mcp.prompt
def trip_summary(trip_id: str) -> str:
    """Summarise a trip's spending."""
    return (f"Use list_expenses and get_balances for trip {trip_id}. Summarise the total spend, "
            "the biggest expenses and who is up or down, in five short bullet points.")


def main() -> None:
    if os.getenv("MCP_TRANSPORT", "stdio") == "http":
        # Stateless Streamable HTTP: any replica can serve any request behind a load balancer.
        mcp.run(transport="http", host="0.0.0.0", port=int(os.getenv("PORT", "8000")), path="/mcp")
    else:
        mcp.run()  # STDIO for local hosts (Claude Desktop, Kiro, VS Code)


if __name__ == "__main__":
    main()
