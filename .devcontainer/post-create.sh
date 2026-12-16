#!/usr/bin/env bash
set -euo pipefail

echo "python3:    $(python3 --version)"
echo "uv:         $(uv --version)"
echo "databricks: $(databricks --version)"
echo "gh:         $(gh --version | head -n 1)"

if [ -f uv.lock ]; then
  uv sync --frozen --all-groups
else
  uv sync --all-groups
fi

uv run ruff --version
uv run pytest --version
