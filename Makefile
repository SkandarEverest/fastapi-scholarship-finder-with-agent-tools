run:
	uv run uvicorn app.main:app --reload

install:
	uv sync
	uv run playwright install chromium

lint:
	uv run ruff check .

format:
	uv run ruff format .