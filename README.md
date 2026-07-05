# CrewAI-Projects

A collection of AI-powered financial analysis projects built with [CrewAI](https://crewai.com) — a framework for orchestrating autonomous AI agents.

## Projects

### 1. Financial Researcher

Researches any company and generates a comprehensive financial report. Uses two agents:
- **Researcher** — gathers latest news, financials, and market data
- **Analyst** — synthesizes findings into a polished report

```bash
cd financial_researcher
crewai run
# Enter a company name when prompted
```

### 2. Stock Picker

Finds trending companies in a given sector, researches them, and picks the best investment opportunity. Uses four agents in a hierarchical workflow:
- **Trending Company Finder** — scans news for hot companies
- **Financial Researcher** — deep-dives into each company
- **Stock Picker** — selects the best pick
- **Manager** — orchestrates the workflow

```bash
cd stock_picker
crewai run
# Uses "Technology" sector by default (editable in main.py)
```

## Prerequisites

- Python >=3.10, <3.14
- [uv](https://docs.astral.sh/uv/) package manager
- OpenAI API key (or configured LLM provider) in each project's `.env`

## How to Run

Each project is self-contained with its own `pyproject.toml`. Navigate into either folder and run:

```bash
uv sync
crewai run
```

Output files are written to `output/` inside each project folder.
