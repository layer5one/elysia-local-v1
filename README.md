# elysia-local (V1 skeleton)

Hardline, offline-first local Elysia. Minimal service exposing `/health` and a stub core loop.

## Quick start

```bash
# using uv (https://github.com/astral-sh/uv)
uv venv
uv sync
uv run just run
```

Or, if `just` is installed:

```bash
just bootstrap
just run
```

## Endpoints
- `GET /health` → `{ "ok": true }`
