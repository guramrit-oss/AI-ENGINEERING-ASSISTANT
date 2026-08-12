import argparse
import json
import os
import sys
import subprocess
from dotenv import load_dotenv

# Load .env but let worker decide mock override
load_dotenv()

def parse_args():
    p = argparse.ArgumentParser(description='Run live orchestrator with safety')
    p.add_argument('--force-fallback', action='store_true', help='Force the worker to emit fallback JSON and exit')
    p.add_argument('--timeout', type=int, default=120, help='Worker timeout in seconds')
    return p.parse_known_args()[0]


ARGS = parse_args()
WORKER = os.path.join(os.path.dirname(__file__), 'run_worker.py')
TIMEOUT_SECONDS = ARGS.timeout

print('START_RUN', flush=True)
try:
    # Prepare environment for worker
    env = os.environ.copy()
    if ARGS.force_fallback:
        env['FORCE_FALLBACK'] = '1'

    # Start the worker and stream its stdout/stderr
    proc = subprocess.Popen(
        [sys.executable, WORKER],
        stdout=subprocess.PIPE,
        stderr=subprocess.STDOUT,
        text=True,
        env=env,
    )

    print('WORKER_PID=', proc.pid, flush=True)
    # Stream output with a simple timeout loop and capture fallback JSON when emitted
    import time
    start = time.time()
    collecting_fallback = False
    fallback_lines = []
    try:
        while True:
            line = proc.stdout.readline()
            if line:
                # Detect the worker signaling a fallback JSON block
                stripped = line.strip()
                if stripped == 'FALLBACK_OUTPUT_JSON:':
                    collecting_fallback = True
                    continue
                if collecting_fallback:
                    fallback_lines.append(line)
                # Still print worker output for visibility
                print(line, end='', flush=True)
            if proc.poll() is not None:
                break
            if time.time() - start > TIMEOUT_SECONDS:
                proc.kill()
                raise subprocess.TimeoutExpired(args=[WORKER], timeout=TIMEOUT_SECONDS)
        returncode = proc.returncode
        print('\nWORKER_RETURN_CODE=', returncode, flush=True)

        # If fallback JSON was captured, parse and emit cleanly
        if fallback_lines:
            try:
                fb_text = ''.join(fallback_lines).strip()
                fb_obj = json.loads(fb_text)
                print('\n--- FALLBACK Requirements (parsed) ---\n')
                print(json.dumps(fb_obj, indent=2))
                print('\nAFTER_RUN (fallback)', flush=True)
                sys.exit(0)
            except Exception as e:
                print('AFTER_RUN_EXCEPTION', flush=True)
                print('ERROR: Failed to parse fallback JSON:', type(e).__name__, str(e), flush=True)
                sys.exit(5)

        if returncode != 0:
            print('AFTER_RUN_EXCEPTION', flush=True)
            print('ERROR: Worker failed with return code', returncode, flush=True)
            sys.exit(returncode)

        print('AFTER_RUN', flush=True)
    except subprocess.TimeoutExpired:
        print('AFTER_RUN_EXCEPTION', flush=True)
        print('ERROR: Worker timed out after', TIMEOUT_SECONDS, 'seconds', flush=True)
        sys.exit(2)
    except Exception as e:
        print('AFTER_RUN_EXCEPTION', flush=True)
        print('ERROR (streaming):', type(e).__name__, str(e), flush=True)
        sys.exit(4)
except Exception as e:
    print('AFTER_RUN_EXCEPTION', flush=True)
    print('ERROR:', type(e).__name__, str(e), flush=True)
    sys.exit(3)
