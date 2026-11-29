# Technical Mistakes, Bias Detections & Fixes (`mistakes.md`)

> Every technical failure—whether caught during self-review, unit testing, E2E testing, or backtest execution—must be documented here with its Plan/Task reference, root cause, verified fix date, and human approval (if required).

---

## Mistake Entry Template

### `[M-001]` <Short Title of Bug / Bias / Failure>
- **Plan ID:** `PLAN_<YYYY>`
- **Task ID:** `TASK_<XXXX>`
- **Detected At:** `<Phase 2 Self-Review | Unit Test | E2E Test | Iteration N>`
- **Category:** `Technical Failure | Business Failure` (`Lookahead Bias | Data Alignment | Edge Case Bug | Test Bug | Environment | Escalation`)
- **Affected File(s):** `<src/.../file.py>`, `<tests/.../test_file.py>`
- **Symptom / Error Message:**
  ```text
  <Exact pytest failure, assertion error, or bias diagnostic>
  ```
- **Root Cause:** `<Clear explanation of why the bug or bias occurred>`
- **Fix Applied:** `<Exact code/logic change made to resolve it>`
- **Fix Date:** `<YYYY-MM-DD | Pending>`
- **Regression Test Added:** `<Name of unit/E2E test ensuring this cannot recur>`
- **Fix Commit Hash:** `<hash>`
- **Requires Human Approval:** `No | Yes` *(Set to `Yes` if the agent cannot decide and requires human input)*
- **Approver:** `<Name / GitHub Handle | N/A>`
- **Approved Date:** `<YYYY-MM-DD | N/A>`
