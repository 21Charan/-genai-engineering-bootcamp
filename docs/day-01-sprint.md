# Day 1 Sprint — Repository Foundation

> Simulated one-day engineering sprint. This is the paper trail a real team would
> produce for this work: ticket → branch → code → tests → PR → review → docs.

---

## 1. Learning Goal
Stand up a professional Python repository and run a complete Git/GitHub workflow:
issue → feature branch → commits → pull request → code review → merge. Understand
**why** each piece exists, not just how to type the commands.

## 2. Business Context
Before a team can build a GenAI product, it needs a place to build it. A clean,
consistent repo is the foundation everything else depends on. Companies care about
this because it determines onboarding speed, code review quality, CI reliability,
and how safely many engineers can work in parallel. A sloppy foundation (no tests,
secrets in code, no structure) creates compounding cost on every future change.

## 3. Engineering Task

> **Issue #1 — Bootstrap the `genai-engineering-bootcamp` repository**
>
> Acceptance Criteria:
> - Standard `src/` layout Python package that installs cleanly
> - Runnable entrypoint that works **with or without** an API key
> - Unit tests that pass offline
> - Secrets handled via `.env` (never committed)
> - Core docs in place (README, ROADMAP, CHANGELOG, journal)
> - Issue + PR templates

## 4. GitHub Issue

**Title:** `[Day 1] Bootstrap repository foundation and runnable hello module`

**Description:**
We need the initial project skeleton so future days have somewhere to land. This
includes packaging, a thin OpenAI client, an offline-safe demo entrypoint, tests,
and baseline documentation.

**Acceptance Criteria**
- [x] `src/genai_bootcamp` package installs via `pip install -e .`
- [x] `python -m genai_bootcamp.hello` prints a reply in mock mode (no key needed)
- [x] `pytest` is green with zero network access
- [x] `.env.example` documents required secrets; real `.env` is git-ignored
- [x] README/ROADMAP/CHANGELOG/LEARNING_JOURNAL created

**Definition of Done**
- [x] Code runs, tests pass, docs updated, PR reviewed and approved

**Priority:** P1 (blocks all later days)

**Labels:** `setup`, `infra`, `docs`

## 5. Feature Branch
```
feature/repo-foundation
```
Branching rationale: work happens on a short-lived feature branch off `main`, never
directly on `main`. This keeps `main` always-releasable and makes the change
reviewable as a single PR.

## 6. Implementation
Key modules (see `src/genai_bootcamp/`):

| File | Responsibility |
|------|----------------|
| `config.py` | Load settings/secrets from env in one place; expose `has_api_key` |
| `client.py` | `ChatClient` — prompt → reply, with deterministic **mock fallback** |
| `hello.py` | `greet()`, `run()`, and a `__main__` CLI entrypoint |

**Design decisions**
- **`src/` layout** so tests import the *installed* package, surfacing packaging
  bugs early (a flat layout can import loose files and hide them).
- **Mock fallback** in `ChatClient` so the repo runs and tests pass with no key.
  This keeps CI free and deterministic.
- **Lazy import** of the `openai` SDK — only constructed when a key exists, so
  mock-mode runs and unit tests don't depend on the network or the SDK config.

**Alternatives considered**
- A provider-agnostic layer (LiteLLM/LangChain) up front — rejected as premature
  abstraction for Day 1. Revisit only if a later day needs multi-provider support.

## 7. Unit Tests
See `tests/test_hello.py`. Coverage:
- `greet()` output contract (default + named)
- `ChatClient` defaults to mock mode without a key
- Mock reply is deterministic (so we can assert on it)
- Empty prompt raises `ValueError`
- `run()` includes the greeting and reports `[mode: mock]`

**Why tests matter here:** they pin the public contract so future refactors can't
break it silently, and they prove the repo is verifiable offline.

## 8. Pull Request

**Title:** `feat: bootstrap repository foundation and runnable hello module`

**Description:** Implements Issue #1. Adds the package skeleton, an offline-safe
chat client, the Day 1 demo entrypoint, unit tests, and baseline docs. `Closes #1`.

**Changes Made**
- Scaffolded repo tree and `src/` package
- Added `config`, `client` (mock fallback), and `hello` modules
- Added pytest suite (6 tests)
- Added pyproject/requirements/.gitignore/.env.example
- Added README, ROADMAP, CHANGELOG, LEARNING_JOURNAL, issue/PR templates

**Testing Performed**
- `pytest` → 6 passed, offline
- `python -m genai_bootcamp.hello` → prints greeting + mock reply

**Checklist**
- [x] Tests pass locally
- [x] Docs updated
- [x] No secrets committed
- [x] Conventional Commits used

## 9. Code Review (Senior Engineer)

> **Reviewer notes — approved with minor follow-ups for later days**
>
> **Strengths**
> - Mock-mode design is the right call: deterministic, offline-testable, CI-friendly.
> - Clean separation (config / client / entrypoint). Single responsibility respected.
> - Lazy SDK import keeps import time low and tests independent of the network.
>
> **Improvements (non-blocking)**
> - Add a typed return for embeddings before Day 5 so the client surface stays cohesive.
> - Consider a `--json` output flag on the CLI once we have structured outputs (Day 6).
>
> **Performance** — N/A at this size; no hot paths. Live calls will need timeout +
> retry handling before any production use (track for Day 20).
>
> **Security** — Good: secrets via `.env`, `.gitignore` covers it, no keys in code.
> Add `.env` to a pre-commit secret scan when CI lands (Day 19).
>
> **Maintainability** — Strong. Docstrings explain *why*, not just *what*. Tests
> double as living documentation.

## 10. Commit Messages (Conventional Commits)
```
chore: scaffold repository structure and tooling
feat: add config and OpenAI chat client with mock fallback
feat: add hello entrypoint for Day 1 smoke test
test: add unit tests for hello module
docs: add README, ROADMAP, CHANGELOG, journal, and Day 1 sprint
docs: add GitHub issue and pull request templates
```

## 11. Interview Preparation
See [`interview-prep/day-01.md`](../interview-prep/day-01.md).

## 12. Daily Documentation
Updated this sprint: `README.md`, `CHANGELOG.md`, `LEARNING_JOURNAL.md`, and this file.
