#!/bin/sh
# Run all the checks of the stubs. Stop at the first check that fails.
# Run: sh scripts/check.sh
set -eu
cd "$(dirname "$0")/.."

run() {
    echo "== $*"
    uv run --locked "$@"
}

run ruff check scripts tests
run ruff format --check scripts tests
run mypy src/fipy-stubs
run mypy --python-version 3.10 src/fipy-stubs
run python -m mypy.stubtest fipy --allowlist stubtest-allowlist.txt --mypy-config-file pyproject.toml
run pyright
run mypy tests
run pytest
run python scripts/count_untyped.py
