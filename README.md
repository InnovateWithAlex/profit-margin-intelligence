# Profit & Margin Intelligence

*App Studio · Build. Show. Share. · Episode V02*

Winning more customers through lower prices may reduce profit disproportionately. A revenue-only target overlooks the contribution lost on every unit sold.

This local decision tool is intended for finance business partners, FP&A teams, sales leaders, pricing managers and SME owners. It makes price, volume and cost trade-offs explicit, rather than evaluating a discount against revenue alone. It calculates the volume required to maintain the original absolute operating profit; it does not predict actual demand.

### Example: a 10% price reduction

| Metric | Baseline | Price reduction | Volume recovery |
|---|---:|---:|---:|
| Selling price | €100 | €90 | €90 |
| Units sold | 1,000 | 1,000 | 1,334 |
| Revenue | €100,000 | €90,000 | €120,060 |
| Contribution | €40,000 | €30,000 | €40,020 |
| Operating profit | €15,000 | €5,000 | €15,020 |
| Operating margin | 15.0% | 5.6% | 12.5% |

At unchanged volume and costs, a 10% price cut reduces operating profit by 66.7%. At least 334 additional whole units (+33.4%) are needed to preserve €15,000 profit. Restoring absolute profit does not restore the original margin. All data are synthetic; the results were verified by automated tests and operator scenario testing.

### Management decision framework

| Information | User and possible action | Suggested measurement |
|---|---|---|
| Unit contribution and operating profit | Finance: challenge discount economics | Actual realised unit contribution and profit versus plan |
| Required volume and uplift | Sales: assess whether the discount plan is achievable | Incremental units sold versus target, win rates and realised price |
| Margin and cost sensitivity | Operations: evaluate incremental cost or capacity constraints | Actual variable cost per unit, utilisation and margin variance |

Expected value is better-informed pricing discussions and transparent trade-offs. No demonstrated real-world ROI or improvement is claimed. Possible extensions include product mix, step costs, capacity and demand scenarios validated with actual evidence.

## Application preview

![Actual application screenshot](assets/alpine_1080x1350.png)

The screenshot shows the working application with synthetic data. Studio mode presents the principal metrics and controls together. Original 22-second 4:5 and 9:16 demonstrations and silent masters are preserved separately; no media binaries are included in this source candidate or authorised for distribution yet.

## How it works

```mermaid
flowchart LR
 A[Synthetic assumptions] --> B[Scenario controls]
 B --> C[FastAPI]
 C --> D[Python Decimal model]
 D --> E[Verified metrics and comparisons]
 E --> F[Management review and action]
 F --> B
```

Revenue = price × units. Variable cost = unit variable cost × units. Contribution = (price − unit variable cost) × units. Operating profit = contribution − fixed cost. Operating margin = 100 × profit / revenue, undefined at zero revenue. Required whole units = ceil((original profit + scenario fixed cost) / unit contribution) when contribution per unit is positive; otherwise the positive profit target is unattainable. Additional units = max(0, required − current volume). Uplift compares required units with the original 1,000-unit baseline. Targets above the supported input limit are displayed but cannot be applied. Decimal arithmetic is used.

No price elasticity, demand prediction, capacity constraints, step costs, tax or financing. The model assumes constant per-unit variable cost and fixed costs within a scenario. Invalid assumptions are rejected; the UI marks retained previous results stale. Educational, not investment or pricing advice.

## Architecture

Python, Decimal and FastAPI; TypeScript, native SVG/CSS primitives, animated signed comparison bars. NumPy and Pillow are development/production dependencies. React, Vite, ECharts and Motion were not installed due to registry access restrictions. Native components keep the runtime lightweight and separate calculation logic from rendering. Playwright and FFmpeg are optional development/production tools. No Node.js is needed for the compiled frontend at runtime. All processing is local; no cloud, external AI, or telemetry is implemented. No authentication; bind to loopback only.

| Path | Purpose |
|---|---|
| `app/model.py` | Financial logic and validation |
| `app/main.py` | API and static frontend serving |
| `frontend/` | Editable TypeScript source and shared components |
| `app/static/` | Compiled browser interface and CSS |
| `data/` | Synthetic data |
| `tests/` | Automated financial and API tests |
| `scripts/` | Browser checks and media generation |
| `assets/` | Actual screenshots |
| `docs/` | Licence and dependency evidence |

## Run on Windows

Python 3.11.9 was tested on Windows. Open PowerShell in this repository root:

```powershell
python -m venv .venv
.\.venv\Scripts\python.exe -m pip install -r requirements.txt
.\.venv\Scripts\python.exe -m uvicorn app.main:app --host 127.0.0.1 --port 8766
```

Open http://127.0.0.1:8766 in a browser; stop the server using Ctrl+C in its terminal. Use a new virtual environment per repository. Requirements pin direct dependencies, not a fully portable transitive lock. Initial package installation requires network access.

## Data dictionary

`data/baseline.csv` contains one synthetic baseline row; V02 does not provide a user file import feature.

| Field | Meaning / validation |
|---|---|
| price | EUR selling price per unit; 0–10,000, max two decimals |
| volume | Whole units; 0–1,000,000 |
| variable_cost | EUR variable cost per unit; 0–10,000, max two decimals |
| fixed_cost | EUR fixed operating costs; 0–100,000,000, max two decimals |

The interactive controls support exact numeric entry and quick sliders. The baseline remains fixed; reset restores it.

## API

| Method | Path | Purpose |
|---|---|---|
| GET | `/api/baseline` | Original assumptions |
| POST | `/api/profit` | Scenario JSON; returns baseline, active metrics and volume target |
| GET | `/api/sample` | Baseline CSV |
| GET | `/docs` | FastAPI interactive API specification |

Example: `{"price":"90.00","volume":1000,"variable_cost":"60.00","fixed_cost":"25000.00"}`. Invalid inputs return HTTP 422.

## Verification and development

```powershell
.\.venv\Scripts\python.exe -m pip install -r requirements-dev.txt
.\.venv\Scripts\python.exe -m pytest -q
```

Expected: **97 tests pass**. The owner reproduced that count on Windows. The observed third-party Starlette/AnyIO deprecation warning is not a failed test. Browser checks in the restricted development environment used the real compiled UI and ASGI model through an in-process bridge; direct local HTTP execution was subsequently confirmed on Windows. The model tests do not certify production suitability.

Use `tsc -p tsconfig.json` to rebuild after modifying TypeScript (compiler installed separately). Make focused changes, add regression tests, rebuild generated JS where needed, review the diff and commit both source and compiled changes. See [CONTRIBUTING.md](CONTRIBUTING.md).

For recording, install Playwright Chromium with `.\.venv\Scripts\python.exe -m playwright install chromium`, install FFmpeg separately, and run the local server in a separate terminal. Then run:

```powershell
.\.venv\Scripts\python.exe scripts/record_demo.py
.\.venv\Scripts\python.exe scripts/score.py
```

Media creation uses sampled application states and genuine code excerpts. It can overwrite generated files in `assets/`; use a disposable development copy, not the frozen review archive. The soundtrack is procedurally generated without supplied third-party samples. See licensing conditions before distribution.

## AI and human review

AI-assisted development helped produce the software, documentation and procedural media generation code. Deterministic Python code performs the calculations; there is no runtime AI agent, LLM call or external AI service. The project owner reviewed the financial scenarios, Windows execution, visual interface and demonstration assets. Future AI capabilities, if any, are proposals only.

## Release history and licence

V02 introduced the commercial contribution model, Alpine theme, Midnight switch and signed comparison bars. 97 tests passed on Windows; owner accepted the UI, Studio mode, both video formats and original soundtrack on 1 December 2026. Master formally accepted and froze V02 on the same date.

Software version: **1.0.0**, independent of the App Studio episode number and historical API version. See [CHANGELOG.md](CHANGELOG.md). Original source is licensed under [MIT](LICENSE), copyright (c) 2026 Alexander Naudé. Third-party dependencies retain their own licences; see [licensing and notices](docs/LICENSING.md). Illustrative media distribution is separate from the code licence.
