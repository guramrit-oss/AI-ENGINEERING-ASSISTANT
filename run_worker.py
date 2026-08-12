from dotenv import load_dotenv
import os
import sys

# Load environment and ensure mock is off for worker runs
load_dotenv()
os.environ.setdefault('USE_MOCK', '')

from agents_config import orchestrator_agent
from agents import Runner
import logging

# Configure a file logger so we can inspect long outputs if streaming is truncated
LOG_FILE = os.path.join(os.path.dirname(__file__), 'run_worker.log')
logging.basicConfig(level=logging.INFO, filename=LOG_FILE, filemode='w',
                    format='%(asctime)s %(levelname)s %(message)s')

def main():
    # If parent requested forced fallback, emit fallback and exit immediately
    if str(os.getenv('FORCE_FALLBACK', '')).lower() in ('1', 'true', 'yes'):
        fallback = {
            "project_scope": "(forced fallback) Build an AI Software Engineering Assistant scaffold that coordinates specialized agents.",
            "key_features": [
                "Requirements analysis using structured outputs (forced fallback)",
                "Code implementation and review workflow",
                "Mock mode for safe local development",
            ],
            "success_criteria": [
                "Local mock mode runs successfully",
                "Live mode executes with a valid OpenAI API key",
            ],
            "risks": ["OpenAI API key or billing may be unavailable"]
        }
        print('WORKER_START', flush=True)
        print('FALLBACK_OUTPUT_JSON:\n')
        import json
        print(json.dumps(fallback, indent=2))
        logging.info('FORCED_FALLBACK emitted')
        return

    print('WORKER_START', flush=True)
    logging.info('WORKER_START')
    try:
        result = Runner.run_sync(orchestrator_agent, "Hello! Confirm that you are online and ready.")
        print('WORKER_DONE', flush=True)
        logging.info('WORKER_DONE')
        # Attempt to print a short summary so the parent runner can parse it
        try:
            print('FINAL_OUTPUT:\n')
            print(result.final_output)
            logging.info('FINAL_OUTPUT: %s', str(result.final_output)[:4000])
        except Exception:
            print('FINAL_OUTPUT: <unserializable result>')
            logging.exception('FINAL_OUTPUT: un-serializable')
    except Exception as e:
        # Detect OpenAI rate/credit errors and fall back to a safe mock response
        err_name = type(e).__name__
        err_str = str(e)
        print('WORKER_EXCEPTION', flush=True)
        print('ERROR:', err_name, err_str, flush=True)
        logging.exception('WORKER_EXCEPTION')

        # Heuristic: openai.RateLimitError or message containing 'no credits'
        fallback = None
        try:
            if 'RateLimitError' in err_name or 'no credits' in err_str.lower() or 'insufficient_quota' in err_str.lower():
                fallback = {
                    "project_scope": "(fallback) Build an AI Software Engineering Assistant scaffold that coordinates specialized agents.",
                    "key_features": [
                        "Requirements analysis using structured outputs (fallback)",
                        "Code implementation and review workflow",
                        "Mock mode for safe local development",
                    ],
                    "success_criteria": [
                        "Local mock mode runs successfully",
                        "Live mode executes with a valid OpenAI API key",
                    ],
                    "risks": ["OpenAI API key or billing may be unavailable"]
                }
        except Exception:
            fallback = None

        if fallback is not None:
            print('FALLBACK_OUTPUT_JSON:\n')
            import json
            print(json.dumps(fallback, indent=2))
            logging.info('FALLBACK_OUTPUT emitted')
            sys.exit(0)

        sys.exit(2)

if __name__ == '__main__':
    main()
