#!/usr/bin/env bash
# Recreates the Day 1 commit history with your local Git.
# Run once from the repo root (Git Bash / WSL / macOS / Linux).
# Delete any existing .git first: rm -rf .git
set -e

git init
git config user.name "Charan"
git config user.email "charaninti21@gmail.com"
git branch -M main

git add .gitignore .env.example requirements.txt pyproject.toml notebooks/.gitkeep projects/.gitkeep scripts/.gitkeep docs/architecture/.gitkeep
git commit -m "chore: scaffold repository structure and tooling"

git checkout -b feature/repo-foundation

git add src/genai_bootcamp/__init__.py src/genai_bootcamp/config.py src/genai_bootcamp/client.py
git commit -m "feat: add config and OpenAI chat client with mock fallback"

git add src/genai_bootcamp/hello.py
git commit -m "feat: add hello entrypoint for Day 1 smoke test"

git add tests/__init__.py tests/test_hello.py
git commit -m "test: add unit tests for hello module"

git add README.md ROADMAP.md CHANGELOG.md LEARNING_JOURNAL.md docs/day-01-sprint.md interview-prep/day-01.md
git commit -m "docs: add README, ROADMAP, CHANGELOG, journal, and Day 1 sprint"

git add .github/ISSUE_TEMPLATE.md .github/PULL_REQUEST_TEMPLATE.md SETUP_GIT.md setup_git.bat setup_git.sh
git commit -m "docs: add GitHub issue and pull request templates"

echo
echo "Done. Run: git log --oneline --graph --all"
