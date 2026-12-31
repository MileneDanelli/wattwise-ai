# Wattwise AI — Learning log

**Student** — Milene Danelli  
**Current lesson** — [Week 01, Lesson 01 — Modern Python Engineering](COURSE.md#lesson-01-sequence)  
**Status** — In progress · 0 of 30 lessons verified

## Resume here

Exercise 01D. For three hourly readings [1.0, 0.0, 5.0], calculate the average and peak. Explain why the zero counts.

## Weekly tracker

| Week | Focus | Verified lessons | Status |
| --- | --- | --- | --- |
| 01 | Python, API and storage | 0/5 | In progress |
| 02 | Data engineering | 0/5 | Planned |
| 03 | Forecasting | 0/5 | Planned |
| 04 | Anomalies and model operations | 0/5 | Planned |
| 05 | Agents and MCP | 0/5 | Planned |
| 06 | Frontend, evaluation and deployment | 0/5 | Planned |

## 2026-12-30 — Week 01, Lesson 01

### Starting checks

- Ubuntu 22.04.5 LTS, Intel Core Ultra 5 125H, about 16 GB RAM. CPU-first study plan.
- System Python 3.10.12. The backend virtual environment uses Python 3.12.16. The project package imports from `backend/src`.
- uv 0.14.0 verified the lockfile offline. FastAPI and Pydantic are installed.
- Ruff passed on `src`. mypy reported a missing return in each of the three unfinished functions. No project tests found.

### Review checklist

- [x] Explain the function signature and agree on expected behavior for the total.
- [x] Show the first test failing, then passing after implementation. All three total tests went from failing to passing. Ruff passed. mypy still reports missing returns for average and peak.
- [ ] Review all three functions and tests, including empty inputs.
- [ ] Run Ruff, mypy and pytest. Explain what each checks.
- [ ] Answer a new example independently and record feedback.

**Concepts introduced** — Project environment and function type hints.  
**Verified understanding** — Milene identified the list element type and expected return type.  
**Exercise 01A complete** — Milene calculated 2.5 kWh and explained why missing measurements should raise an error. She correctly identified that Python does not enforce type hints at runtime and mypy can flag an incompatible argument before execution.
**Exercise 01B complete** — Milene explained the original `None` result, why an expected exception passes the test and which test would fail without validation. All three tests passed again.

**Exercise 01C complete** — Milene identified the branch taken for each case and correctly predicted that an unhandled exception stops both prints. We reviewed how execution continues after a handled exception.

**Exercise 01D** — The mentor implemented average and peak for equal intervals. Four new tests failed before implementation. All seven tests now pass, and Ruff and mypy passed. Understanding check pending.
**Next lesson after review** — Week 01, Lesson 02, separating calculation rules from input handling.

## Future lesson entries

Record the date, lesson, time spent, exercises, test results, review feedback, concepts explained independently, open questions and next exercise. Update the weekly count only after verifying both the work and understanding.
