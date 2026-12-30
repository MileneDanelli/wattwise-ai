# Wattwise AI — Learning log

**Student** — Milene Danelli  
**Current lesson** — [Week 01, Lesson 01 — Modern Python Engineering](COURSE.md#lesson-01-sequence)  
**Status** — In progress · 0 of 30 lessons verified

## Resume here

Exercise 01A is open. Read the signature of `calculate_total_consumption` in [energy.py](backend/src/wattwise/energy.py). Each value is energy used in a separate hour, in kWh. Explain the input and output types, predict the total for `[0.5, 1.25, 0.75]` and propose what should happen for `[]`. Give a reason. No code yet.

After discussing the answer, write a first pytest test for the total. Leave average and peak for later.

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

- [ ] Explain the function signature and agree on expected behavior for the total.
- [ ] Show the first test failing, then passing after implementation.
- [ ] Review all three functions and tests, including empty inputs.
- [ ] Run Ruff, mypy and pytest. Explain what each checks.
- [ ] Answer a new example independently and record feedback.

**Concepts introduced** — Project environment and function type hints.  
**Verified understanding** — Pending the first answer.  
**Implementation review** — Pending student work.  
**Next lesson after review** — Week 01, Lesson 02, separating calculation rules from input handling.

## Future lesson entries

Record the date, lesson, time spent, exercises, test results, review feedback, concepts explained independently, open questions and next exercise. Update the weekly count only after verifying both the work and understanding.
