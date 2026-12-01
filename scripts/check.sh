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
# NumPy 2.3 and older need more allowlist entries.
allowlist="--allowlist stubtest-allowlist.txt"
old_numpy="import numpy, sys; sys.exit(tuple(map(int, numpy.__version__.split('.')[:2])) >= (2, 4))"
if uv run --locked python -c "$old_numpy"; then
    allowlist="$allowlist --allowlist stubtest-allowlist-numpy-2.3.txt"
fi
# $allowlist holds two words for each file, so do not quote it.
# shellcheck disable=SC2086
run python -m mypy.stubtest fipy $allowlist --mypy-config-file pyproject.toml
run pyright
run mypy tests
run pytest
run python scripts/count_untyped.py
