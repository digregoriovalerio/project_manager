@echo off
set "DEPS_PATH=%~dp0%deps"
set "PATH=%DEPS_PATH%\make\bin;%PATH%"
set "PATH=%DEPS_PATH%\python;%PATH%"
set "PATH=%DEPS_PATH%\uv;%PATH%"
set "PATH=%DEPS_PATH%\node;%PATH%"
if not exist .venv (
    uv venv
    uv sync --all-extras
)