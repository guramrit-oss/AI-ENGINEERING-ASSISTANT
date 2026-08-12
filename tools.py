import os
import subprocess
from agents import function_tool

@function_tool
def list_repo_files(repo_path: str = ".") -> str:
    """Lists all relevant repository files."""
    if not os.path.exists(repo_path):
        return f"Directory '{repo_path}' not found."
    files = []
    for root, _, filenames in os.walk(repo_path):
        for name in filenames:
            if name.endswith((".py", ".md", ".json", ".yml", ".yaml")):
                files.append(os.path.relpath(os.path.join(root, name), repo_path))
    return "\n".join(sorted(files)) if files else "No repository files found."

@function_tool
def search_repo(query: str, repo_path: str = ".", max_results: int = 30) -> str:
    """Searches repository files for matching text and returns context snippets."""
    if not os.path.exists(repo_path):
        return f"Directory '{repo_path}' not found."
    matches = []
    for root, _, filenames in os.walk(repo_path):
        for name in filenames:
            if name.endswith((".py", ".md", ".json", ".yml", ".yaml")):
                file_path = os.path.join(root, name)
                try:
                    with open(file_path, "r", encoding="utf-8") as f:
                        for lineno, line in enumerate(f, start=1):
                            if query.lower() in line.lower():
                                matches.append(f"{os.path.relpath(file_path, repo_path)}:{lineno}: {line.strip()}")
                                if len(matches) >= max_results:
                                    return "\n".join(matches)
                except Exception:
                    continue
    return "\n".join(matches) if matches else f"No matches for '{query}'."

@function_tool
def read_repo_file(file_path: str) -> str:
    """Reads the contents of a specified file."""
    if not os.path.exists(file_path):
        return f"File '{file_path}' not found."
    with open(file_path, "r", encoding="utf-8") as f:
        return f.read()

@function_tool
def run_pytest(test_folder: str = ".") -> str:
    """Executes pytest unit tests."""
    try:
        res = subprocess.run(["pytest", test_folder], capture_output=True, text=True, timeout=60)
        return res.stdout if res.stdout else res.stderr
    except Exception as e:
        return f"Execution error: {str(e)}"

@function_tool
def apply_code_patch(file_path: str, new_content: str) -> str:
    """Applies code patch to a file. Interactive approval required.

    Options presented to the human:
    - `yes`: apply the change directly
    - `branch`: create a new git branch, commit the change, and keep the working tree
    - `no`: reject the operation

    If git operations fail, a patch file is written next to the target file as a fallback.
    """
    import difflib
    import subprocess
    import datetime
    import json

    if not os.path.exists(file_path):
        return f"File '{file_path}' not found."

    # Read current content
    with open(file_path, "r", encoding="utf-8") as f:
        old = f.read()

    # Create unified diff for human review
    diff = ''.join(difflib.unified_diff(old.splitlines(keepends=True), new_content.splitlines(keepends=True), fromfile=f"a/{file_path}", tofile=f"b/{file_path}"))

    print(f"\n⚠️ [HUMAN APPROVAL REQUIRED] Proposed changes to '{file_path}':")
    print("-" * 80)
    print(diff)
    print("-" * 80)
    print("Options: [yes] apply now, [branch] create git branch and commit, [no] reject")
    choice = input("Choose option (yes/branch/no): ").strip().lower()

    if choice == "yes":
        try:
            with open(file_path, "w", encoding="utf-8") as f:
                f.write(new_content)
            return f"Successfully updated {file_path}."
        except Exception as e:
            return f"Failed to write file: {type(e).__name__} {e}"

    if choice == "branch":
        # Try to create a branch and commit the change
        try:
            # determine git root
            git_root = subprocess.run(["git", "rev-parse", "--show-toplevel"], capture_output=True, text=True, check=True).stdout.strip()
        except Exception:
            # CalledProcessError or FileNotFoundError (git missing) -> treat as no git
            git_root = None

        branch_name = f"ai-patch/{datetime.datetime.now(datetime.timezone.utc).strftime('%Y%m%dT%H%M%SZ')}"

        if git_root:
            try:
                # create branch
                subprocess.run(["git", "checkout", "-b", branch_name], check=True)
                # write file
                with open(file_path, "w", encoding="utf-8") as f:
                    f.write(new_content)
                subprocess.run(["git", "add", file_path], check=True)
                subprocess.run(["git", "commit", "-m", f"AI patch: {file_path}"], check=True)
                return f"Created branch {branch_name} and committed changes to {file_path}."
            except subprocess.CalledProcessError as e:
                # rollback branch if created and an error occurred
                try:
                    subprocess.run(["git", "checkout", "-"], check=False)
                    subprocess.run(["git", "branch", "-D", branch_name], check=False)
                except Exception:
                    pass
                # fall back to writing a patch file
                patch_path = file_path + ".ai.patch"
                try:
                    with open(patch_path, "w", encoding="utf-8") as pf:
                        pf.write(diff)
                    return f"Git operation failed ({e}). Wrote patch to {patch_path}."
                except Exception as e2:
                    return f"Git operation failed ({e}) and failed to write patch ({e2})."
        else:
            # Git not available, write patch file
            patch_path = file_path + ".ai.patch"
            try:
                with open(patch_path, "w", encoding="utf-8") as pf:
                    pf.write(diff)
                return f"Git not available. Wrote patch to {patch_path}."
            except Exception as e:
                return f"Failed to write patch file: {type(e).__name__} {e}"

    return "Operation rejected by user."

@function_tool
def get_system_logs() -> str:
    """Retrieves recent execution logs."""
    return "LOGS: System operational. Ready for execution."
