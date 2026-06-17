"""Central configuration.

Why a dedicated config module instead of reading os.environ everywhere?
- One place to see every setting the app needs.
- Easy to mock/override in tests.
- Keeps secrets out of business logic.
"""

from __future__ import annotations

import os
from dataclasses import dataclass

from dotenv import load_dotenv

# Load variables from a local .env file if present. In production these come
# from the real environment instead, so this is a no-op there.
load_dotenv()


@dataclass(frozen=True)
class Settings:
    """Immutable snapshot of runtime configuration."""

    openai_api_key: str | None
    chat_model: str
    embedding_model: str

    @property
    def has_api_key(self) -> bool:
        """True when a real OpenAI key is configured.

        When False, the client runs in deterministic mock mode so the repo
        is fully testable offline and CI never needs live credentials.
        """
        return bool(self.openai_api_key)


def load_settings() -> Settings:
    """Build a Settings object from the current environment."""
    return Settings(
        openai_api_key=os.getenv("OPENAI_API_KEY"),
        chat_model=os.getenv("OPENAI_CHAT_MODEL", "gpt-4o-mini"),
        embedding_model=os.getenv("OPENAI_EMBEDDING_MODEL", "text-embedding-3-small"),
    )
