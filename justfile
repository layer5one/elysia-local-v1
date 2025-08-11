
bootstrap:
	u venv && uv sync

run:
	uv run uvicorn apps.service.main:app --host 0.0.0.0 --port 8000

cli ARGS="":
	uv run python -m apps.cli $(ARGS)

lint:
	uv run ruff check .

format:
	uv run ruff format .

type:
	uv run mypy packages

test:
	uv run pytest -q
