# Trip Splitter MCP server (production version)

Companion code for the **"Beyond the videos"** section of the MCP తెలుగులో course.
Built with FastMCP 4.1.8 and the MCP **2026-07-28** spec (stateless). Tested: `uv run pytest` → 4 passed.

## Run

```bash
uv sync
uv run pytest -q                                   # in-memory tests, no network
uv run trip-splitter                               # STDIO (Claude Desktop, Kiro, VS Code)
MCP_TRANSPORT=http PORT=8000 uv run trip-splitter  # stateless Streamable HTTP at /mcp
MCP_URL=http://127.0.0.1:8000/mcp uv run python examples/client_demo.py
```

## Auth (optional, for remote deployments)

Set `JWKS_URI` (or `JWT_PUBLIC_KEY`), `JWT_ISSUER`, `JWT_AUDIENCE` and `PUBLIC_URL` (use the same value for
`JWT_AUDIENCE` and the server URL). The server then publishes `/.well-known/oauth-protected-resource/mcp`,
rejects tokens for other audiences, and hides `delete_expense` from tokens without the `trips:write` scope.

## Files

- `src/trip_splitter/domain.py`: splitting, balances, settle-up (pure Python)
- `src/trip_splitter/fx.py`: currency conversion (Frankfurter API)
- `src/trip_splitter/storage.py`: SQLite (`TRIP_DB` env); use Postgres for 2+ replicas
- `src/trip_splitter/server.py`: tools, resources, prompts, auth, stateless elicitation
- `examples/client_demo.py`, `examples/agent_loop.py`: using the server from your own code / agent
- `Dockerfile`: non-root container (`/data` for the demo database)
