# Module 01 — Wattwise AI

**Goal** — Build a local energy analytics platform. A user can inspect past energy use, see a forecast, check unusual readings and ask questions about the results.

Plan for 20 hours a week over six weeks (120 hours). The full five-module course is about 480 hours. Use free, open-source tools, small datasets and CPU training. Run services only when needed. Ask before using any paid service.

## How we study

Each lesson has a four-hour budget. Start with one problem, discuss why it matters, then implement a small change. Reserve time for tests, code review and an explanation in your own words. Split a lesson across sessions when useful.

Milene writes the code. The mentor gives one exercise at a time, reviews the work and asks a question about a new case. Record evidence in [PROGRESS.md](PROGRESS.md). A lesson is complete only after both the implementation and understanding are verified.

## Week 01 — Python architecture, FastAPI and databases

| Lesson | Practice | Evidence for review |
| --- | --- | --- |
| 01 · Modern Python Engineering | Explore uv, the project environment and the src layout. Read type hints and write small functions for energy use. | Tests for total, average and peak. Explain empty inputs and the different roles of Ruff, mypy and pytest. |
| 02 · Application structure | Separate calculation rules from input handling. Compare Python modules with Laravel services. | Call the same rules from two tests without starting a server. Explain the dependency direction. |
| 03 · HTTP API | Use FastAPI and Pydantic to validate readings and return a summary. | Test a valid request and an invalid one. Explain where validation belongs. |
| 04 · Data storage | Start PostgreSQL locally with Docker. Model meters and readings with SQLAlchemy. Create an Alembic migration. | Apply the migration to an empty database. Test a duplicate reading and explain the key. |
| 05 · Integration | Save readings and query a time range. Study when TimescaleDB helps with time-based data. | Demonstrate a request from API to database and back. Test the time range boundaries. |

### Lesson 01 sequence

1. Read the signature of the total function. Agree on the unit, expected result and empty input behavior.
2. Write a first pytest test. Run it against the unfinished function and explain the failure.
3. Implement only the total. Check the result and explain what the type checker can verify.
4. Define average and peak for equal intervals. Decide how to handle missing data before writing tests and code.
5. Review the changes, run the three checks and explain a new example. Record lessons learned.

**Week review** — Show how one reading moves through the system. Explain how you could change storage without changing the calculation.

## Week 02 — Data engineering and exploration

| Lesson | Practice | Evidence for review |
| --- | --- | --- |
| 01 · Data source | Choose a small public energy dataset. Check its license, units, timestamps and interval length. | Document the source and explain whether values are interval totals or meter counters. |
| 02 · Loading data | Use Polars to read a sample, select columns and set types. | Compare row counts before and after import. Test a broken row. |
| 03 · Data quality | Find duplicates, missing intervals and time zone problems. | Produce a quality report. Explain the difference between zero use and a missing reading. |
| 04 · Exploration | Compare hourly and daily use. Plot weekdays and weekends. | Present two patterns and one possible data issue. Check one daily total by hand. |
| 05 · Repeatable imports | Connect the cleaning steps to storage. Run the same import twice. | Show that a second run creates no duplicates and report rejected rows. |

**Week review** — Pick one surprising value and trace it back to the original file.

## Week 03 — Machine learning and forecasting

| Lesson | Practice | Evidence for review |
| --- | --- | --- |
| 01 · Forecast question | Choose one meter and a forecast horizon, the time ahead to predict. Split data by time into training, validation and final test periods. | Draw the dates and explain what is known at prediction time. |
| 02 · Baseline | Build a simple reference forecast. Calculate mean absolute error (MAE), the average size of a mistake in kWh. | Check a small example by hand and record the baseline score. |
| 03 · Features | Create model inputs from the calendar and past readings. Study leakage, when future information enters training inputs. | Test that changing a future reading cannot change an earlier input. |
| 04 · Model comparison | Train a scikit-learn regression model and a small XGBoost model on CPU. | Compare validation errors and training time on the same periods. |
| 05 · Backtesting | Repeat evaluation across several past dates. Select a model, then evaluate once on the final period. | Report errors by hour and justify the choice, even if the baseline wins. |

**Week review** — Demonstrate one forecast and explain when a user should be careful with it.

## Week 04 — Anomaly detection and model operations

| Lesson | Practice | Evidence for review |
| --- | --- | --- |
| 01 · Unusual readings | Study the differences between forecasts and actual use. Set an alert threshold using past data. | Explain one useful alert and one false alarm. |
| 02 · Detection quality | Compare the threshold with Isolation Forest on a small sample. Label simulated events separately from real observations. | Count missed events and false alarms. Explain limits of simulated tests. |
| 03 · Experiment tracking | Use local MLflow to record data versions, settings, metrics and model files. | Repeat one run from its recorded settings and compare results. |
| 04 · Model serving | Load a saved model in the API. Check input columns and model version. | Compare an API prediction with an offline prediction. Test a missing model file. |
| 05 · Monitoring | Track missing readings, changing input patterns and forecast errors as actual values arrive. | Simulate a broken input and demonstrate recovery with a previous version. |

**Week review** — Trace one alert to the data, model version and decision rule. If time allows, compare a tiny PyTorch network with the baseline on CPU.

## Week 05 — AI agents, local language models and MCP

| Lesson | Practice | Evidence for review |
| --- | --- | --- |
| 01 · Local inference | Try a small language model with Ollama. Measure memory use and response time. | Compare answers with known readings and document hardware limits. |
| 02 · Tool calls | Give the model read-only tools for summaries and forecasts. Validate arguments with Pydantic. | Test a valid period, invalid dates and missing data. |
| 03 · Agent workflow | Use LangGraph to choose a tool, inspect its result and stop. Limit repeated calls. | Trace a successful request and a tool failure. Explain when a direct API call is simpler. |
| 04 · Model Context Protocol | Expose one read-only tool through MCP, a shared way for clients to discover and call tools. | Call it from a local client and compare its output with the original function. |
| 05 · Reliable answers | Ask for units, dates and supporting values. Handle questions outside the available data. | Check answers against tool results and record unsupported claims. |

**Week review** — Show which numbers came from the tool and explain how the agent handles a missing reading.

## Week 06 — Frontend, evaluation and deployment

| Lesson | Practice | Evidence for review |
| --- | --- | --- |
| 01 · Dashboard | Use Next.js and TypeScript to show actual use, forecasts and alerts. | Verify units, dates, loading, empty and error states. |
| 02 · Assistant interface | Connect the question form to the agent. Show the data behind each answer. | Demonstrate a supported question and a request with no matching data. |
| 03 · AI evaluation | Create a fixed set of questions. Score tool choice, numeric accuracy and response time. Inspect traces with local Langfuse if memory allows. | Compare two runs and explain one failure using a trace. |
| 04 · Automated checks | Run pytest, Ruff, mypy and frontend checks locally. Prepare a GitHub Actions workflow. | Show a failing check and verify the fix locally. |
| 05 · Local deployment | Package the services with Docker Compose. Document startup, health checks and recovery. | Start from a clean setup, run a small end-to-end test and demonstrate recovery. |

**Final review** — Import readings, display a forecast, investigate an alert and ask the assistant to explain it. Present test results, model errors, hardware limits and one improvement for Module 02.
