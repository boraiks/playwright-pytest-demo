# playwright-pytest-demo

![tests](https://github.com/boraiks/playwright-pytest-demo/actions/workflows/tests.yml/badge.svg)

UI and API test automation for a small industrial monitoring web app, built with
**Playwright** and **pytest**. The application under test is intentionally minimal —
the focus of this project is the **test suite and the engineering practices around
it**, not the app itself.

## What this project demonstrates

- **UI and API testing in one suite** — browser-driven tests through Playwright, plus direct API tests against the same service.
- **Positive, negative, and boundary testing** — valid flows, rejected bad input, and edge cases: HTTP 401 for bad credentials, 404 for unknown resources, and 422 for out-of-range values.
- **Test infrastructure** — a pytest fixture automatically starts the system under test before the tests run and shuts it down afterward, so `pytest` is the only command needed.
- **Continuous integration** — every push runs the full suite on a clean machine via GitHub Actions.
- **AI-assisted test authoring** — tests generated and verified with GitHub Copilot and the Playwright MCP server, which lets the agent inspect the real DOM and write tests against it instead of guessing selectors.

## Tech stack

| Layer | Choice |
| --- | --- |
| System under test | FastAPI + a small static HTML/JS UI |
| UI testing | Playwright (`page` fixture, `data-testid` locators) |
| API testing | Playwright (`APIRequestContext`) |
| Test runner | pytest + `pytest-playwright` |
| Test infrastructure | pytest fixture that auto-starts / stops the app |
| CI | GitHub Actions (runs on every push) |
| AI-assisted authoring | Playwright MCP + GitHub Copilot (agent mode) |

## How it works

```mermaid
flowchart TD
    push["git push"] --> ci["GitHub Actions (CI)"]
    ci --> pytest

    subgraph run["Test run"]
        pytest["pytest"] --> fixture["conftest fixture starts & stops the app"]
        fixture --> app["FastAPI app (system under test)"]
        app --> ui["UI tests — Playwright drives a browser"]
        app --> api["API tests — Playwright APIRequestContext"]
        ui --> assertions["assertions (expect / assert)"]
        api --> assertions
        assertions --> result["pass / fail"]
    end

    subgraph authoring["AI-assisted authoring"]
        copilot["GitHub Copilot (agent mode)"] --> mcp["Playwright MCP"]
        mcp --> browser["real browser inspects live DOM"]
        browser --> gen["writes a Playwright test"]
    end

    gen -.->|added to suite| ui
```

## Getting started

```bash
# install dependencies
pip install -r requirements.txt

# install the browser Playwright drives
playwright install chromium

# run the whole suite (the app starts and stops automatically)
python -m pytest
```

Demo login: **operator / siemens123**

## Project structure

```
app/                  # system under test (FastAPI + a small static UI)
  main.py             # REST API endpoints + serves the login page
  static/index.html   # login page / dashboard
tests/                # the test suite: UI, API, and an AI-generated test
conftest.py           # fixtures: auto-starts and stops the app under test
requirements.txt      # dependencies
.github/workflows/    # CI pipeline (runs pytest on every push)
.vscode/mcp.json      # Playwright MCP server config for AI-assisted testing
```

## The system under test

A small FastAPI app that serves a login page and a REST API for industrial devices —
listing devices, reading sensor values, and updating an alarm threshold with input
validation. It exists only to give the tests a realistic target and is deliberately
kept small.

## AI-assisted testing

Part of the suite was authored using the [Playwright MCP](https://github.com/microsoft/playwright-mcp)
server together with GitHub Copilot in agent mode. The agent opens a real browser,
inspects the live page, and writes a Playwright test based on what it actually sees.
Every AI-generated test was reviewed and verified by hand before being kept.
