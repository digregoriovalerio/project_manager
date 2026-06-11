.PHONY: help
help:
	@echo "Available commands:"
	@echo "  make lint      - Run linter"
	@echo "  make format    - Run formatter"
	@echo "  make typecheck - Run type checker"
	@echo "  make check     - Run all checks"

.PHONY: lint
lint:
	uv run ruff check --fix .

.PHONY: format
format:
	uv run ruff format .

.PHONY: typecheck
typecheck:
	uv run pyright .

.PHONY: check
check: lint format typecheck
