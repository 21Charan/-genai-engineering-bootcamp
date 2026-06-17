# Learning Journal

An engineer's daily log. Each entry captures what I built, what I learned, what tripped me up, and what I'd say about it in an interview.

---

## Day 1 — 2026-06-17 — Git, GitHub, environment & project structure

**Learning goal:** Set up a professional Python repository and run a real Git/GitHub workflow end to end.

**What I built**
- Scaffolded the full repo tree (`src/`, `tests/`, `docs/`, etc.) using a `src/` layout package.
- Wrote `genai_bootcamp.hello`, a small OpenAI-backed module that greets and (optionally) calls a chat model. It falls back to a deterministic **mock mode** when no API key is present, so the repo runs and tests pass offline.
- Added pytest unit tests, packaging via `pyproject.toml`, and `.env`-based config.
- Created issue + PR templates and ran the issue → branch → commit → PR → review loop.

**What I learned**
- Why a `src/` layout beats a flat layout: it prevents accidentally importing the package from the working directory instead of the installed one, which catches packaging bugs early.
- Conventional Commits (`feat:`, `fix:`, `docs:`, `test:`, `chore:`, `refactor:`) make history readable and enable automated changelogs/versioning.
- Secrets belong in `.env` (git-ignored); `.env.example` documents required keys without leaking them.
- Designing for **offline testability** (mock mode) means CI doesn't need a paid API key and tests stay fast and deterministic.

**What tripped me up / watch-outs**
- Remember to `pip install -e .` so the package is importable in tests.
- Never commit a real `.env`. The `.gitignore` covers it, but double-check `git status` before committing.

**Interview-ready takeaway**
> "I structure repos with a `src/` layout and an installable package so tests run against the installed code, not loose files. I keep API calls behind a thin client with a mock fallback so the suite is deterministic and CI doesn't need live credentials."

---
<!-- New day entries go above this line, newest at top is also fine — keep it consistent. -->
