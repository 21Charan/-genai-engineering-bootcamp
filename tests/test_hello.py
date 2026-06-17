"""Unit tests for the Day 1 surface.

Why these tests matter
----------------------
- They lock in the *contract* of `greet`, `ChatClient`, and `run` so future
  refactors can't silently break behavior.
- They prove the repo works **offline** (mock mode) — a reviewer or CI runner
  with no API key can still get a green suite.
- They document expected behavior better than prose: the asserts ARE the spec.
"""

from __future__ import annotations

import pytest

from genai_bootcamp.client import MOCK_PREFIX, ChatClient
from genai_bootcamp.config import Settings
from genai_bootcamp.hello import greet, run


def _mock_settings() -> Settings:
    """Settings with no API key -> forces mock mode (no network)."""
    return Settings(openai_api_key=None, chat_model="x", embedding_model="y")


def test_greet_default():
    assert greet() == "Hello, engineer! Welcome to the GenAI Engineering Bootcamp."


def test_greet_with_name():
    assert greet("Charan").startswith("Hello, Charan!")


def test_client_defaults_to_mock_without_key():
    client = ChatClient(settings=_mock_settings())
    assert client.mode == "mock"


def test_chat_mock_is_deterministic():
    client = ChatClient(settings=_mock_settings())
    out = client.chat("hello world")
    assert out == f"{MOCK_PREFIX}You said: hello world"


def test_chat_rejects_empty_prompt():
    client = ChatClient(settings=_mock_settings())
    with pytest.raises(ValueError):
        client.chat("   ")


def test_run_includes_greeting_and_mode(monkeypatch):
    # Ensure no key leaks in from the environment during this test.
    monkeypatch.delenv("OPENAI_API_KEY", raising=False)
    output = run("ping")
    assert "Welcome to the GenAI Engineering Bootcamp." in output
    assert "[mode: mock]" in output
