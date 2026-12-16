# data-analysis-stock

Personal US stock, ETF, and sector analytics with trailing stop-loss vs. buy-and-hold simulation.
A pure-Python package (`src/`) feeds a Databricks Medallion warehouse (Bronze → Silver → Gold),
visualized in Power BI Desktop via DirectQuery. See [lifecycle/inception.md](lifecycle/inception.md)
and [lifecycle/adrs/](lifecycle/adrs/) for architecture and decisions.

## Development Setup — Dev Container (Recommended)

1. Install Docker and VS Code (or Antigravity) with the Dev Containers extension.
2. Open this folder and choose **Reopen in Container**.
3. The container provides Python 3.12, `uv`, Databricks CLI, `gh`, and the recommended extensions.

Notes:
- The virtual environment lives in `/opt/venv` (`UV_PROJECT_ENVIRONMENT=/opt/venv`), so it never
  conflicts with a `.venv/` on a Windows host or Linux sandbox sharing the same folder.
- On first creation `.devcontainer/post-create.sh` generates `uv.lock` if absent. Commit it so
  CI (`uv sync --frozen`) passes.

## Using `uv` Outside the Dev Container

Keep the venv outside the synced workspace folder:

```bash
export UV_PROJECT_ENVIRONMENT="$HOME/.venvs/data-analysis-stock"
uv sync --all-groups
```

## Common Commands

```bash
uv run pytest
uv run ruff check .
uv run ruff format .
uv lock
databricks auth login
```

## Secrets & Environment Variables

Copy `.env.example` to `.env` (gitignored) and fill in values. Cloud workflows use Databricks
Secrets. Never commit credentials.

## Power BI Desktop (Windows Host)

Power BI Desktop runs natively on Windows against the Databricks Serverless SQL Warehouse in
DirectQuery mode. Save dashboards as a Power BI Project (`.pbip`) for Git-friendly diffs.
