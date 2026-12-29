#!/usr/bin/env bash
# Run the format, lint and type checks (no tests).
# Every check runs even if an earlier one fails; exits 1 if any failed.

set -uo pipefail
cd "$(dirname "${BASH_SOURCE[0]}")/.." || exit 1

failed=()

run() {
    local name=$1
    shift
    echo "==> $name"
    "$@" || failed+=("$name")
    echo
}

run "ruff format" uv run ruff format --check .
run "ruff lint" uv run ruff check .
run "mypy" uv run mypy src bin

if ((${#failed[@]})); then
    printf 'Failed: %s\n' "${failed[@]}"
    exit 1
fi
echo "All checks passed"
