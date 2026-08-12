import argparse
import json
import os
from dotenv import load_dotenv
from agents import Runner
from agents_config import orchestrator_agent, requirements_agent
from models import RequirementsAnalysisReport

# Load .env without overwriting existing environment variables from the test runner.
load_dotenv(override=False)


def parse_args() -> argparse.Namespace:
    parser = argparse.ArgumentParser(description="AI Software Engineering Assistant")
    parser.add_argument(
        "--task",
        choices=["orchestrate", "requirements"],
        default="orchestrate",
        help="Run the orchestrator or perform a requirements analysis."
    )
    parser.add_argument(
        "--prompt",
        type=str,
        default="Hello! Confirm that you are online and ready.",
        help="Prompt text sent to the selected agent."
    )
    args, _ = parser.parse_known_args()
    return args


def run_requirements_analysis(prompt: str, use_mock: bool):
    if use_mock:
        return RequirementsAnalysisReport(
            project_scope="Build an AI Software Engineering Assistant scaffold that coordinates specialized agents.",
            key_features=[
                "Requirements analysis using structured outputs",
                "Code implementation and review workflow",
                "Mock mode for safe local development",
            ],
            success_criteria=[
                "Local mock mode runs successfully",
                "Live mode executes with a valid OpenAI API key",
                "Agents can reason over repository state",
            ],
            risks=[
                "OpenAI API key or billing may be unavailable",
                "Agent responses may require structured validation",
            ],
        )

    result = Runner.run_sync(requirements_agent, prompt)
    output = result.final_output
    try:
        parsed = json.loads(output)
        return RequirementsAnalysisReport.parse_obj(parsed)
    except Exception:
        return output


def main():
    openai_key = os.getenv("OPENAI_API_KEY")
    use_mock = str(os.getenv("USE_MOCK", "")).lower() in ("1", "true", "yes")

    if not openai_key and not use_mock:
        raise ValueError("OPENAI_API_KEY not found in .env file! Set OPENAI_API_KEY or USE_MOCK=true for local testing.")

    args = parse_args()
    print("--- Starting AI Software Engineering Assistant ---")

    if args.task == "requirements":
        analysis = run_requirements_analysis(args.prompt, use_mock)
        if isinstance(analysis, RequirementsAnalysisReport):
            print(analysis.model_dump_json(indent=2))
        else:
            print(analysis)
        return

    if use_mock:
        class MockResult:
            final_output = "Mock response: Agent is online and ready."

        result = MockResult()
    else:
        result = Runner.run_sync(
            orchestrator_agent,
            args.prompt,
        )

    print("\nAgent Response:\n")
    print(result.final_output)


if __name__ == "__main__":
    main()