FROM python:3.13-slim
COPY --from=ghcr.io/astral-sh/uv:latest /uv /usr/local/bin/uv
WORKDIR /app
COPY pyproject.toml uv.lock README.md ./
COPY src ./src
RUN uv sync --frozen --no-dev && mkdir -p /data && chown 1000:1000 /data
# Demo storage only: SQLite on one container. With 2+ replicas, point storage at RDS Postgres.
ENV MCP_TRANSPORT=http PORT=8000 TRIP_DB=/data/trips.db
EXPOSE 8000
USER 1000
CMD ["/app/.venv/bin/trip-splitter"]
