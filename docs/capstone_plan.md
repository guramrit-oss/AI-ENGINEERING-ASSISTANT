# Capstone Plan

## Goal
Build an AI Software Engineering Assistant that coordinates specialized agents to:
- Analyze requirements
- Implement code changes
- Review code quality
- Create documentation
- Run tests and fix failing cases
- Investigate bugs and report root causes

## Architecture
- `app.py`: Runner entry point with mock/live execution mode
- `agents_config.py`: Agent definitions and handoff workflow
- `tools.py`: Repository introspection, search, test execution, and patching tools
- `models.py`: Structured output models for agent reports

## Agent Roles
- Requirements Analyst: maps user goals to structured requirements
- Coding Assistant: applies code changes and creates new files
- Code Reviewer: inspects code quality and architecture
- Documentation Writer: produces docs and usage guidance
- Testing Agent: runs pytest and summarizes results
- Bug Investigator: identifies root causes and suggested fixes
- Orchestrator: coordinates the workflow and delegates tasks

## Execution Modes
- Mock mode: `USE_MOCK=true` returns a canned response for local dev
- Live mode: uses `OPENAI_API_KEY` and the OpenAI Agents SDK

## Next Steps
1. Confirm live execution environment and API access
2. Add richer tests and CI validation
3. Expand `README.md` and add architecture docs
4. Validate `tools.py` functions from the agent runtime
