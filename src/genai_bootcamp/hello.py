"""Day 1 smoke test: prove the package is installed and the client works.

Run it:
    python -m genai_bootcamp.hello
    python -m genai_bootcamp.hello "Explain tokens in one sentence"

Without an OPENAI_API_KEY it runs in mock mode and still prints a reply, so the
repo is demonstrably runnable on a fresh clone with zero credentials.
"""

from __future__ import annotations

import sys

from .client import ChatClient


def greet(name: str = "engineer") -> str:
    """Return a friendly greeting. Pure function -> trivially unit-testable."""
    return f"Hello, {name}! Welcome to the GenAI Engineering Bootcamp."


def run(prompt: str | None = None) -> str:
    """Greet, then echo a model reply for `prompt` (defaulted if none given)."""
    client = ChatClient()
    question = prompt or "Say hi back in one short sentence."
    reply = client.chat(question)
    return f"{greet()}\n[mode: {client.mode}] {reply}"


def main(argv: list[str] | None = None) -> int:
    args = argv if argv is not None else sys.argv[1:]
    prompt = " ".join(args) if args else None
    print(run(prompt))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
