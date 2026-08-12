$branch = 'fix/agents-shadow-and-secrets'
$commitMsg = 'Fix: avoid local agents package shadowing; add mock fallback, remove leaked key, add tests and docs'

Write-Host "Creating branch $branch..."
git checkout -b $branch

Write-Host "Staging files..."
git add agents_config.py app.py .env.example .gitignore README.md requirements.txt tests

Write-Host "Committing..."
git commit -m $commitMsg

Write-Host "Pushing to origin/$branch..."
git push -u origin $branch

if (Get-Command gh -ErrorAction SilentlyContinue) {
    Write-Host "Opening PR with gh..."
    gh pr create --title "Fix: prevent agents package shadowing, remove leaked key, add mock mode and tests" --body "This PR fixes local package shadowing of the official 'agents' package, removes an exposed API key from the repo, adds a mock fallback for local testing, provides tests, and updates docs and requirements." --base main
} else {
    Write-Host "Branch pushed. Use the GitHub web UI to open a PR from $branch to your target branch (e.g. main)."
}
