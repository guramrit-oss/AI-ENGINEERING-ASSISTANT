import importlib
import os
import sys


def test_app_mock(monkeypatch, capsys):
    # Ensure mock mode is enabled before importing the app
    monkeypatch.setenv("USE_MOCK", "true")

    # Import (or reload) the app module so it picks up the env var
    import app
    importlib.reload(app)

    # Run main and capture stdout
    app.main()
    captured = capsys.readouterr()
    assert "Mock response: Agent is online and ready." in captured.out


def test_app_requirements_mode(monkeypatch, capsys):
    monkeypatch.setenv("USE_MOCK", "true")
    monkeypatch.setenv("OPENAI_API_KEY", "dummy")
    monkeypatch.setattr(sys, "argv", ["app.py", "--task", "requirements", "--prompt", "Analyze this repo."])

    import app
    importlib.reload(app)

    app.main()
    captured = capsys.readouterr()
    assert "project_scope" in captured.out
    assert "key_features" in captured.out
    assert "success_criteria" in captured.out
