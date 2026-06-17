"""A thin wrapper around the OpenAI chat API.

Design decisions
----------------
1. **Single responsibility:** this module only knows how to turn a prompt into
   a text reply. Prompt-building, RAG, agents, etc. are layered on later days.
2. **Mock fallback:** when no API key is configured, `chat()` returns a
   deterministic canned reply instead of calling the network. This keeps the
   whole repo runnable and testable offline, which is exactly what you want in
   CI and for reviewers who don't have a key.
3. **Lazy import of `openai`:** we only import/construct the SDK client when we
   actually have a key. That means tests and mock-mode runs don't even need the
   package configured, and import time stays cheap.

Alternatives considered
------------------------
- A full provider-agnostic abstraction (LiteLLM/LangChain). Rejected for Day 1:
  it adds dependencies and indirection before we need them. We'll revisit if a
  later day requires multi-provider support (see ROADMAP).
"""

from __future__ import annotations

from .config import Settings, load_settings

MOCK_PREFIX = "[mock] "


class ChatClient:
    """Turns a user prompt into a model reply (real or mocked)."""

    def __init__(self, settings: Settings | None = None) -> None:
        self.settings = settings or load_settings()
        self._client = None  # lazily constructed only when a key exists

    @property
    def mode(self) -> str:
        """'live' when calling the real API, otherwise 'mock'."""
        return "live" if self.settings.has_api_key else "mock"

    def chat(self, prompt: str) -> str:
        """Return a reply to `prompt`.

        In mock mode the reply is deterministic so tests can assert on it.
        In live mode it calls the OpenAI Chat Completions API.
        """
        if not prompt or not prompt.strip():
            raise ValueError("prompt must be a non-empty string")

        if not self.settings.has_api_key:
            return self._mock_reply(prompt)

        return self._live_reply(prompt)

    # --- internals -------------------------------------------------------

    def _mock_reply(self, prompt: str) -> str:
        """Deterministic stand-in used when no API key is present."""
        return f"{MOCK_PREFIX}You said: {prompt.strip()}"

    def _live_reply(self, prompt: str) -> str:
        """Call the real OpenAI API. Imported lazily so mock mode needs no SDK."""
        from openai import OpenAI  # local import on purpose (see module docstring)

        if self._client is None:
            self._client = OpenAI(api_key=self.settings.openai_api_key)

        response = self._client.chat.completions.create(
            model=self.settings.chat_model,
            messages=[{"role": "user", "content": prompt}],
        )
        return response.choices[0].message.content or ""
