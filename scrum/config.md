# Solo Scrum Configuration & Working Agreements (`data-analysis-stock`)

This file defines the project-specific Scrum parameters, GitHub Project #1 field IDs, native Issue Type IDs, Release Milestone format, Definition of Ready (DoR), and Definition of Done (DoD) for `BECodingSpace/data-analysis-stock`.

## Sprint & Capacity Parameters

```yaml
sprint_length_days: 14          # 2-week classic sprints (10 working days, Mon–Fri)
sprint_naming: "Sprint N"       # Project #1 Iteration title format (e.g., Sprint 1)
initial_capacity_points: 13     # Baseline until >= 1 completed sprint exists in velocity records
wip_limit: 2                    # Max concurrent open items in Project #1 Status `In progress`
story_point_scale: [1, 2, 3, 5, 8]  # Modified Fibonacci; split any issue > 8 points
```

## Target Repository & Release Milestone

- **Repository:** `BECodingSpace/data-analysis-stock` (`R_kgDOWGBlOw`)
- **Active Release Milestone:** `v0.1.0` (`MI_kwDOWGBlO84BOYqM`, number `1`, `due_on: 2027-01-21T23:59:59Z`)

### Native Organization Issue Types (`BECodingSpace`)

| Issue Type | Node ID | Purpose |
| :--- | :--- | :--- |
| `Epic` | `IT_kwDOFgDouc45ylcN` | High-level capability grouping related stories and tasks |
| `Story` | `IT_kwDOFgDouc45ylq5` | User-facing capability or increment |
| `Task` | `IT_kwDOFgDouc45yj7Q` | Engineering chores, infra setup, or `[Spike]:` timeboxed research |
| `Bug` | `IT_kwDOFgDouc45yj7R` | Defects or production incidents |
| `Feature` | `IT_kwDOFgDouc45yj7S` | General feature request |

## GitHub Project #1 Field Taxonomy

GitHub Project #1 ([Stock Analysis Dashboard](https://github.com/orgs/BECodingSpace/projects/1), `PVT_kwDOFgDouc4Bv20v`) + native Organization Issue Types (`BECodingSpace`) are the single source of truth for workflow state—do **not** duplicate `status:*` or `priority:*` as repository labels.

### Project #1 Fields (`PVT_kwDOFgDouc4Bv20v`)

| Field | Field ID | Values / Options | Meaning |
| :--- | :--- | :--- | :--- |
| **Status** | `PVTSSF_lADOFgDouc4Bv20vzht1ag4` | `Not in milestone` (`TBD — add in Project #1`) | Deferred or future-release item not targeted for the current Release Milestone |
| | | `Backlog` (`27392eb9`) | Current Release Milestone item not yet pulled into a sprint (unrefined or DoR-refined) |
| | | `Sprint backlog` (`cee19389`) | DoR-verified, estimated (`<= 8` pts) item committed to the active sprint and awaiting start |
| | | `In progress` (`ebc08dca`) | Actively being worked on (counted against `wip_limit`) |
| | | `In review` (`335c0845`) | Implementation complete; awaiting PR merge or DoD check |
| | | `Done` (`37305548`) | Verified against Definition of Done and closed |
| **Priority** | `PVTSSF_lADOFgDouc4Bv20vzht1aho` | `P0` (`0d018c44`) | Critical / urgent |
| | | `P1` (`7408516f`) | High |
| | | `P2` (`ed614625`) | Normal / medium |
| | | `P3` (`1f753bb6`) | Low / nice-to-have |
| **Estimate** | `PVTF_lADOFgDouc4Bv20vzht1ahs` | `1`, `2`, `3`, `5`, `8` | Modified Fibonacci story points (split any item `> 8`) |
| **Iteration** | `PVTIF_lADOFgDouc4Bv20vzht1ahw` | `Sprint 1` (`2ba504e8`, `2026-12-14`) | 14-day sprint cadence |
| | | `Sprint 2` (`498a1e09`, `2026-12-28`) | |
| | | `Sprint 3` (`2ac4bd0f`, `2027-01-11`) | |
| | | `Sprint 4` (`8545cf82`, `2027-01-25`) | |

## Definition of Ready (DoR)

An issue may only move to Project #1 Status `Sprint backlog` (`cee19389`) and enter a Sprint Iteration when all of the following hold:

- [ ] Clear goal or user value is described in the issue body
- [ ] Concrete, testable Acceptance Criteria checkboxes are written
- [ ] Estimated in Project #1 **"Estimate"** field (`1`, `2`, `3`, `5`, or `8`); spikes specify an explicit timebox
- [ ] Known dependencies or external blockers are identified (and not blocking start)
- [ ] Assigned a native GitHub Issue **Type** (`Epic`, `Feature`, `Story`, `Task`, or `Bug`) and Project #1 **Priority** (`P0`–`P3`)

## Definition of Done (DoD)

An issue may only be closed (`gh issue close`), moved to Project #1 Status `Done` (`37305548`), and counted toward sprint velocity when all of the following hold:

### Core Solo Scrum Checks
- [ ] All Acceptance Criteria checkboxes on the GitHub Issue are verified and checked off
- [ ] Code/artifacts build cleanly and relevant automated tests or verification checks pass
- [ ] Changes are committed cleanly referencing `#<issue>` (or merged via PR with `Closes #<issue>`)
- [ ] Relevant documentation (`README.md`, comments, or guides) is updated if behavior changed
- [ ] Project #1 **Status** is set to `Done` (`37305548`) when closing the issue

### Project Quality Bar (synced from `lifecycle/concept/definition-of-done.md`)
- [ ] **Financial math & adjusted prices:** Core stock metrics, buy-and-hold baselines, and trailing stop-loss simulations use Tiingo split/dividend-adjusted OHLC prices (`adjOpen`, `adjHigh`, `adjLow`, `adjClose`) and are spot-checked against known examples
- [ ] **Unit & ingestion tests:** Pure-Python `pytest` suites cover all metric formulas and trailing stop-loss/re-entry edge cases, plus mocked/fixture tests verifying ingestion idempotency (zero duplicate rows), proactive Tiingo rate-limit pacing, and continue-on-error logging
- [ ] **Lint, format & CI:** `ruff` lint/format checks and GitHub Actions CI pass cleanly on push/PR before deploying to Databricks
- [ ] **Resilient idempotent pipeline:** Ingestion handles missing data, market holidays, and API errors without halting midway, logs anomalies clearly to `bronze_ingestion_log`, respects Tiingo free-tier limits (`<= 48` symbols/batch within `50` unique symbols/hr), and persists Silver prices via idempotent `DELTA MERGE` on `(symbol, trade_date)`
- [ ] **Power BI DirectQuery smoke check:** Manual Power BI Desktop DirectQuery smoke check verifies expected rendering across relevant granularities (sectors, ETFs, individual stocks) for UI or Gold-schema changes
- [ ] **Docs & secrets hygiene:** Plain-language calculation formulas/assumptions, `README.md`, and Databricks scheduler / Tiingo quota / error-log operational notes are updated when behavior changes; secrets use Databricks Secrets or `.env` (`.env.example` updated, zero hardcoded credentials)
- [ ] **Release gate (`v0.1.0`):** Dashboard and unattended Databricks Workflow are deployed on free-tier infrastructure, and 3 consecutive clean unattended scheduled runs (via temporary daily verification schedule) complete with zero unhandled errors, rate-limit hits, or duplicate records before switching back to weekly and tagging `v0.1.0`
