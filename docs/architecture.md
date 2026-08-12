# Architecture

## Overview
The AI Software Engineering Assistant is built as a multi-agent orchestration system using the OpenAI Agents SDK.

## Components
- `app.py`: application entry point
- `agents_config.py`: defines agent roles, tools, and handoff chain
- `tools.py`: provides repository introspection and execution tools
- `models.py`: defines structured output schemas for reports
- `tests/test_app.py`: validates local mock mode

## Workflow
1. `app.py` loads environment variables and chooses mock or live execution.
2. The `orchestrator_agent` delegates to specialized agents.
3. Agents use tool functions to inspect files, search repo content, and run tests.
4. `apply_code_patch` requires human approval before writing changes.

## Agent Handoffs
- Requirements Analyst -> Coding Assistant -> Code Reviewer
- Documentation Writer -> Testing Agent -> Bug Investigator

## Toolset
- `list_repo_files(repo_path)`: list relevant repo files
- `search_repo(query)`: search repo text with snippets
- `read_repo_file(file_path)`: read file contents
- `run_pytest(folder)`: execute tests
- `apply_code_patch(file_path, new_content)`: patch files with approval
- `get_system_logs()`: return current runtime status
