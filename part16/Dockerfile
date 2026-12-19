# Our agent's image: Python 3.15 + the LangChain series project (same pyproject.toml + uv.lock) + curl. gcc: one dependency (zstandard) builds from source on 3.15.
FROM python:3.15-slim
RUN apt-get update && apt-get install -y --no-install-recommends curl ca-certificates gcc libc6-dev \
 && rm -rf /var/lib/apt/lists/*
COPY --from=ghcr.io/astral-sh/uv:0.13.9 /uv /usr/local/bin/uv
WORKDIR /app
COPY pyproject.toml uv.lock ./
RUN UV_PYTHON_DOWNLOADS=never uv sync --locked --no-install-project
COPY agent.py ./
ENV PATH="/app/.venv/bin:$PATH"
# The sandbox user (uid 1000) needs a working folder it owns; /app stays read-only for it.
RUN mkdir -p /sandbox && chown 1000:1000 /sandbox
WORKDIR /sandbox
