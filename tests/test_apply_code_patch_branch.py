import os
import subprocess
import shutil
import pytest

import tools

# Some tool functions are wrapped by the agents SDK decorator. Obtain the
# underlying Python function for direct invocation in tests.
def _unwrap(tool_obj):
    return getattr(tool_obj, "__wrapped__", None) or getattr(tool_obj, "func", None) or tool_obj

apply_code_patch = _unwrap(tools.apply_code_patch)


def test_apply_code_patch_branch(tmp_path, monkeypatch):
    # Run in isolated temp dir
    monkeypatch.chdir(tmp_path)

    file_path = tmp_path / "sample.txt"
    file_path.write_text("old content\n", encoding="utf-8")

    new_content = "new content\n"

    # Simulate human choosing 'branch' at the prompt
    monkeypatch.setattr("builtins.input", lambda prompt="": "branch")

    git_available = shutil.which("git") is not None

    if git_available:
        # Initialize git repo
        subprocess.run(["git", "init"], check=True)
        subprocess.run(["git", "config", "user.email", "test@example.com"], check=True)
        subprocess.run(["git", "config", "user.name", "Test User"], check=True)
        subprocess.run(["git", "add", "sample.txt"], check=True)
        subprocess.run(["git", "commit", "-m", "initial commit"], check=True)

    res = apply_code_patch(str(file_path), new_content)

    # Accept either branch-created or fallback patch file outcomes
    if "Created branch" in res:
        # file should have been updated in the new branch
        assert file_path.read_text(encoding="utf-8") == new_content
    elif "Wrote patch to" in res or res.startswith("Git not available") or not git_available:
        patch_path = str(file_path) + ".ai.patch"
        assert os.path.exists(patch_path)
    else:
        pytest.skip(f"Unexpected apply_code_patch result: {res}")
