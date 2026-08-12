#!/usr/bin/env bash
set -e
BRANCH=fix/agents-shadow-and-secrets
COMMIT_MSG="Fix: avoid local agents package shadowing; add mock fallback, remove leaked key, add tests and docs"

echo "Creating branch $BRANCH..."
git checkout -b "$BRANCH"

echo "Staging files..."
git add agents_config.py app.py .env.example .gitignore README.md requirements.txt tests

echo "Committing..."
git commit -m "$COMMIT_MSG"

echo "Pushing to origin/$BRANCH..."
git push -u origin "$BRANCH"

if command -v gh >/dev/null 2>&1; then
  echo "Opening PR with gh..."
  gh pr create --title "Fix: prevent agents package shadowing, remove leaked key, add mock mode and tests" --body "This PR fixes local package shadowing of the official 'agents' package, removes an exposed API key from the repo, adds a mock fallback for local testing, provides tests, and updates docs and requirements." --base main
else
  echo "Branch pushed. Use GitHub web UI to open a PR from $BRANCH to your target branch (e.g. main)."
fi
