# Changelog

All notable changes to this project are documented here.
Format follows [Keep a Changelog](https://keepachangelog.com/) and
[Conventional Commits](https://www.conventionalcommits.org/).

## [Unreleased]

### Day 1 — 2026-06-17 — Repository foundation

#### Added
- `feat: scaffold genai-engineering-bootcamp repository structure`
- `feat: add OpenAI-backed hello module with offline mock mode`
- `test: add unit tests for hello module`
- `docs: add README, ROADMAP, LEARNING_JOURNAL, and Day 1 sprint docs`
- `chore: add pyproject, requirements, .gitignore, and .env.example`
- `docs: add GitHub issue and pull request templates`

#### Notes
- Standardized the stack on the OpenAI API with `text-embedding-3-small` for future embedding work.
- `genai_bootcamp.hello` is verifiable offline via mock mode so CI never requires a live key.
