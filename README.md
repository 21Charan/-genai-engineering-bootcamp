# genai-engineering-bootcamp

A 21-day, sprint-driven repository that builds GenAI engineering skills the way they are actually used on a professional software team. Every day is run like a real workday: a ticket, a feature branch, working code, tests, a pull request, a code review, and documentation updates.

This is **not** a notes repo. It is a portfolio project that demonstrates how I work as a GenAI engineer.

## What this repo demonstrates

- Professional Git/GitHub workflow (issues → branches → PRs → reviews → merges)
- Clean Python project structure, packaging, and testing
- LLM fundamentals, embeddings, and semantic search
- Retrieval-Augmented Generation (RAG) systems
- AI agents, tool calling, memory, and multi-agent orchestration
- CI/CD, containerization, and GenAI system design
- Interview readiness across beginner → advanced topics

## Tech stack

| Area | Choice |
|------|--------|
| Language | Python 3.11+ |
| LLM provider | OpenAI API |
| Embeddings | OpenAI `text-embedding-3-small` |
| Testing | pytest |
| Packaging | `pyproject.toml` (PEP 621) |
| Config | `.env` via `python-dotenv` |

## Repository structure

```
genai-engineering-bootcamp/
├── README.md              # This file
├── ROADMAP.md             # 21-day plan and progress tracker
├── CHANGELOG.md           # Conventional-commit style change history
├── LEARNING_JOURNAL.md    # Daily engineer's log
├── pyproject.toml         # Packaging + tool config
├── requirements.txt       # Runtime + dev dependencies
├── .env.example           # Template for secrets (never commit real .env)
├── .gitignore
├── docs/
│   └── architecture/      # Design docs and diagrams
├── notebooks/             # Exploratory Jupyter notebooks
├── projects/              # Standalone capstone-style projects
├── scripts/               # One-off and utility scripts
├── src/genai_bootcamp/    # The installable Python package
├── tests/                 # pytest suite
├── interview-prep/        # Q&A by day and topic
└── .github/               # Issue + PR templates
```

## Quickstart

```bash
# 1. Clone and enter
git clone <your-fork-url> genai-engineering-bootcamp
cd genai-engineering-bootcamp

# 2. Create and activate a virtual environment
python -m venv .venv
source .venv/bin/activate          # Windows: .venv\Scripts\activate

# 3. Install dependencies (editable install of the package)
pip install -r requirements.txt
pip install -e .

# 4. Configure secrets
cp .env.example .env               # then add your OPENAI_API_KEY

# 5. Run the smoke test (works offline in mock mode)
python -m genai_bootcamp.hello

# 6. Run the test suite
pytest
```

> The Day 1 `hello` module runs in **mock mode** without an API key, so the repo is verifiable offline. Add a real `OPENAI_API_KEY` to `.env` to hit the live API.

## Progress

See [ROADMAP.md](ROADMAP.md) for the full 21-day plan. Daily progress is logged in [LEARNING_JOURNAL.md](LEARNING_JOURNAL.md) and summarized in [CHANGELOG.md](CHANGELOG.md).

| Day | Topic | Status |
|-----|-------|--------|
| 1 | Git, GitHub, environment & project structure | ✅ Done |
| 2–21 | See ROADMAP | ⬜ Pending |
