# Finalizing Git (one-time, ~30 seconds)

I built the full Day 1 commit history (6 commits across `main` and a
`feature/repo-foundation` branch) and verified the repo runs and all tests pass.

However, this folder is a mounted Windows drive that the build sandbox can create
files on but **cannot delete from**, and Git needs to delete lockfiles to operate.
So the actual `.git` has to be created by **your** Git on Windows. Two easy options
below — pick one.

A leftover/broken `.git` folder may exist here from the build attempt. **Delete it
first** (it's empty junk):

```powershell
# PowerShell, from inside the repo folder
Remove-Item -Recurse -Force .git
```

---

## Option A — Recreate the clean history with the setup script (recommended)

This produces the exact same 6-commit history using your own Git.

```bat
:: From the repo folder in Command Prompt or PowerShell
setup_git.bat
```

Then verify:

```bash
git log --oneline --graph --all
```

You should see the 6 commits on `main` + `feature/repo-foundation`.

## Option B — Restore my exact commits from the bundle

`genai-bootcamp-day1.bundle` contains the identical history (same commit hashes).

```bash
# In a temp location, NOT inside this folder:
git clone genai-bootcamp-day1.bundle restored
# 'restored/' now contains the repo with full history and both branches.
```

---

## Connecting to GitHub (after either option)

```bash
git remote add origin https://github.com/<your-username>/genai-engineering-bootcamp.git
git push -u origin main
git push -u origin feature/repo-foundation
# Then open a Pull Request on GitHub from feature/repo-foundation -> main
```

That PR is your Day 1 deliverable. Use the description from
[`docs/day-01-sprint.md`](docs/day-01-sprint.md) section 8.
