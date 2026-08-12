# AI Software Engineering Assistant

This project is a capstone implementation of an AI Software Engineering Assistant built on the OpenAI Agents SDK.

## Project Scope

The assistant supports a software development lifecycle by coordinating specialised agents to analyze requirements, implement code, review quality, write documentation, and validate behavior through tests.

## Features

- Multi-agent workflow with specialised roles
- Domain-specific tools for repository analysis and patching
- Structured output models for requirements, reviews, testing, and documentation
- Mock mode for local development without OpenAI credentials
- Human approval workflow for code patching

## Setup

1. Create a Python virtual environment:

```powershell
python -m venv .venv
.venv\Scripts\Activate.ps1
```

2. Install dependencies:

```powershell
.venv\Scripts\pip install -r requirements.txt
```

3. Create `.env` from `.env.example` and set your key:

```powershell
copy .env.example .env
```

4. For local mock testing, set:

```powershell
USE_MOCK=true
```

## Run

```powershell
.venv\Scripts\python.exe app.py
```

## Mock Mode

The project supports `USE_MOCK=true` for development when API access or billing is unavailable.

## API Validation / Live Mode

1. Create `.env` from `.env.example` and add a valid `OPENAI_API_KEY`.
2. Set `USE_MOCK=false` in `.env`.
3. Run the live requirements analysis:

```powershell
.venv\Scripts\python.exe app.py --task requirements --prompt "Analyze this repo and return structured requirements."
```

4. To validate the full orchestrator path, run:

```powershell
.venv\Scripts\python.exe run_live.py
```

5. If the run fails, check:
   - `OPENAI_API_KEY` is present and correct
   - account billing / usage limits
   - internet access from the runtime environment

## Project Documentation

Key files:

- `agents_config.py` — agent definitions and handoff architecture
- `tools.py` — repository tools and APIs used by agents
- `models.py` — structured output models
- `README.md` — project overview and setup
- `tests/test_app.py` — mock-mode test
- `docs/capstone_plan.md` — problem analysis, agent design, and architecture
- `docs/architecture.md` — architecture diagram and handoff flow

## Notes

- If you need live OpenAI execution, set `USE_MOCK=false` and ensure `OPENAI_API_KEY` is valid.
- If you accidentally exposed a key, revoke it immediately and rotate keys.
