# Interview Prep — Day 1: Git, GitHub, Python Projects

Each question lists a model answer and **what the interviewer is testing**.

---

## Beginner

**Q1. What is the difference between Git and GitHub?**
*Model answer:* Git is a distributed version-control system that runs locally and
tracks changes to files over time. GitHub is a cloud platform that hosts Git
repositories and adds collaboration features (pull requests, issues, code review,
CI/CD). You can use Git with no GitHub at all.
*Testing:* Do you understand that the tool and the hosting platform are separate?

**Q2. What does a commit represent?**
*Model answer:* A commit is an immutable snapshot of the repository at a point in
time, identified by a hash, with a message, author, and parent commit(s). History
is a chain (really a DAG) of commits.
*Testing:* Mental model of version history.

**Q3. Why use a virtual environment in Python?**
*Model answer:* It isolates a project's dependencies from the system Python and
other projects, so version conflicts don't leak across projects and installs are
reproducible. You create one with `python -m venv .venv` and activate it.
*Testing:* Basic environment hygiene.

## Intermediate

**Q4. Walk me through a standard feature workflow on a team.**
*Model answer:* Pull latest `main`, create a short-lived feature branch, make small
focused commits, push, open a pull request linked to an issue, get a code review,
address feedback, then squash/merge once CI is green. `main` stays releasable the
whole time.
*Testing:* Do you actually work the way teams work, or just `git commit -am` on main?

**Q5. What are Conventional Commits and why use them?**
*Model answer:* A commit-message convention (`feat:`, `fix:`, `docs:`, `test:`,
`chore:`, `refactor:`, etc.). They make history scannable, enable automated
changelog generation, and can drive semantic version bumps.
*Testing:* Awareness of automation and team conventions.

**Q6. Why a `src/` layout over a flat layout?**
*Model answer:* With a `src/` layout your tests import the *installed* package
rather than loose files in the repo root. That catches packaging mistakes (missing
modules, bad `__init__`) early, because the import path mirrors what users get.
*Testing:* Depth on Python packaging, not just "it works on my machine."

## Advanced

**Q7. How do you keep API keys and secrets out of a repository?**
*Model answer:* Keep them in environment variables loaded from a git-ignored
`.env`, commit only a `.env.example` documenting required keys, add secret scanning
in CI/pre-commit, and rotate any key that is ever committed. Never hard-code keys.
*Testing:* Security instincts and incident awareness.

**Q8. How would you make code that calls a paid LLM API testable in CI?**
*Model answer:* Put the network call behind a thin client and inject a mock/fake in
tests, or run a deterministic offline mode when no key is present. Tests should be
fast, deterministic, and free — they shouldn't hit a billed endpoint. (This repo's
`ChatClient` mock fallback is exactly this pattern.)
*Testing:* Test design and dependency injection under real-world constraints.

## Scenario-Based

**Q9. A teammate accidentally committed a real `.env` with a live key. What now?**
*Model answer:* Treat the key as compromised: rotate/revoke it immediately. Remove
the file from history (`git filter-repo` or BFG) and force-push if it already left
your machine, add `.env` to `.gitignore`, and add secret scanning so it can't
recur. Rotation matters more than scrubbing history, because the key is already
exposed.
*Testing:* Calm, correct incident response and prioritization.

**Q10. Two engineers edited the same file and you hit a merge conflict. Approach?**
*Model answer:* Pull latest, open the conflicted file, read both sides at the
conflict markers, decide the correct combined result with the other author if
needed, remove the markers, run the tests, then commit the resolution. Don't blindly
accept "ours" or "theirs."
*Testing:* Comfort with everyday collaboration friction.
