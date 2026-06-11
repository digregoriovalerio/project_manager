path ?= workspace/new_prj

.PHONY: help
help:
	@echo "Available commands:"
	@echo "  make lint [path=...]      - Run linter"
	@echo "  make format [path=...]    - Run formatter"
	@echo "  make typecheck [path=...] - Run type checker"
	@echo "  make check [path=...]     - Run all checks"
	@echo "  make init                 - Initialize a new project"
	@echo "  make install              - Install the environment"

.PHONY: lint
lint:
	uv run ruff check --fix src

.PHONY: format
format:
	uv run ruff format src

.PHONY: typecheck
typecheck:
	uv run ty check src

.PHONY: check
check: lint format typecheck

.PHONY: install
install:
	uv venv --clear
	uv sync --all-extras

.PHONY: init
init:
	uv run python src/main.py init "$(path)"

