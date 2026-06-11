from pathlib import Path

ROOT_DIR = Path(__file__).parent.parent.resolve()
TEMPLATE_PATH = ROOT_DIR / "template"
DEPENDENCIES_PATH = ROOT_DIR / "deps"

RUN_SCRIPT_FILENAME = "run.bat"
RUN_SCRIPT = r"""
@echo off
set "DEPS_PATH={path}"
set "PATH=%DEPS_PATH%\make\bin;%PATH%"
set "PATH=%DEPS_PATH%\python;%PATH%"
set "PATH=%DEPS_PATH%\uv;%PATH%"
set "PATH=%DEPS_PATH%\node;%PATH%"
if not exist .venv (
    uv venv
    uv sync --all-extras
)
opencode %*
"""
