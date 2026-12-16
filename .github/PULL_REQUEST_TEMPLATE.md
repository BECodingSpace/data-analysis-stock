## Linked Issue

Closes #

## Summary

<!-- Briefly describe what changed and why. -->

## Definition of Done

- [ ] All Acceptance Criteria on the linked issue are satisfied and checked off
- [ ] `pytest` unit/fixture tests pass cleanly (including spot-checked financial math or mocked ingestion idempotency/rate-limit tests where applicable)
- [ ] `ruff` lint & format checks and GitHub Actions CI are green
- [ ] No hardcoded secrets or credentials (`.env.example` / Databricks Secrets references updated if needed)
- [ ] Manual Power BI DirectQuery smoke check passed across relevant granularities (if UI or Gold schema changed)
- [ ] Documentation (`README.md`, methodology formulas, or Databricks/Tiingo ops notes) updated if behavior changed
