from typing import Any
from agents import Agent

# Import tools defensively — some environments may wrap or hide decorated tools
try:
    from tools import (
        list_repo_files,
        read_repo_file,
        search_repo,
        run_pytest,
        apply_code_patch,
        get_system_logs,
    )
except Exception:
    list_repo_files = None
    read_repo_file = None
    search_repo = None
    run_pytest = None
    apply_code_patch = None
    get_system_logs = None

requirements_agent = Agent(
    name="Requirements Analyst",
    instructions=(
        "You are a Requirements Analyst for an AI Software Engineering Assistant. "
        "Analyze the user's project goals, identify features, success criteria, and risks, "
        "and produce a structured requirements summary. "
        "Return a JSON object matching the RequirementsAnalysisReport schema with keys: project_scope, key_features, success_criteria, and risks."
    ),
    tools=[search_repo, list_repo_files, read_repo_file] if list_repo_files else [],
)

coding_agent = Agent(
    name="Coding Assistant",
    instructions=(
        "You are a Coding Assistant. Given a requirements summary, implement code changes, "
        "create new modules, or update existing files. Use read_repo_file and apply_code_patch as needed. "
        "Produce implementation details in a clear, structured output."
    ),
    tools=[read_repo_file, apply_code_patch, search_repo] if read_repo_file else [],
)

code_reviewer_agent = Agent(
    name="Code Reviewer",
    instructions=(
        "You are a Code Reviewer. Review code quality, readability, architecture, and test coverage. "
        "Use read_repo_file and search_repo to inspect the repo, then produce a structured review report."
    ),
    tools=[read_repo_file, search_repo] if read_repo_file else [],
)

documentation_agent = Agent(
    name="Documentation Writer",
    instructions=(
        "You are a Documentation Writer. Create developer-facing documentation, usage guides, and architecture summaries. "
        "Use read_repo_file and list_repo_files to understand the repository and generate clear documentation tasks."
    ),
    tools=[read_repo_file, list_repo_files] if read_repo_file else [],
)

testing_agent = Agent(
    name="Testing Agent",
    instructions=(
        "You are a Testing Agent. Run automated tests, report results, and suggest fixes for failing tests. "
        "Use run_pytest to execute the available test suite."
    ),
    tools=[run_pytest] if run_pytest else [],
)

bug_agent = Agent(
    name="Bug Investigator",
    instructions=(
        "You are a Bug Investigator. Analyze reported issues, inspect code, and identify root causes and fixes. "
        "Use read_repo_file and search_repo to find relevant code and suggest precise bug fixes."
    ),
    tools=[read_repo_file, search_repo] if read_repo_file else [],
)

orchestrator_agent = Agent(
    name="AI Software Engineering Chief of Staff",
    instructions=(
        "You are the orchestrator for an AI Software Engineering Assistant. "
        "Coordinate the Requirements Analyst, Coding Assistant, Code Reviewer, Documentation Writer, Testing Agent, and Bug Investigator. "
        "Break down user goals into tasks, delegate to the right specialist agent, and summarize the final result. "
        "Always seek human approval before applying code patches."
    ),
    tools=[list_repo_files, get_system_logs] if list_repo_files else [],
    handoffs=[
        requirements_agent,
        coding_agent,
        code_reviewer_agent,
        documentation_agent,
        testing_agent,
        bug_agent,
    ],
)
