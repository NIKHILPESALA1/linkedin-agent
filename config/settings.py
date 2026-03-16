"""Application settings and environment configuration."""
from __future__ import annotations

import logging
import os
from dataclasses import dataclass
from pathlib import Path

from dotenv import load_dotenv

load_dotenv()


@dataclass(frozen=True)
class Settings:
    """Centralized runtime configuration for the LinkedIn agent."""

    groq_api_key: str
    groq_model: str
    playwright_headless: bool
    browser_storage_state_path: Path
    drafts_dir: Path
    action_delay_seconds: float



def _to_bool(value: str | None, default: bool = False) -> bool:
    if value is None:
        return default
    return value.strip().lower() in {"1", "true", "yes", "on"}



def load_settings() -> Settings:
    """Load settings from environment variables with sane defaults."""
    drafts_dir = Path(os.getenv("DRAFTS_DIR", "storage/drafts"))
    storage_state = Path(os.getenv("BROWSER_STORAGE_STATE", "storage/linkedin_state.json"))

    settings = Settings(
        groq_api_key=os.getenv("GROQ_API_KEY", ""),
        groq_model=os.getenv("GROQ_MODEL", "llama-3.1-8b-instant"),
        playwright_headless=_to_bool(os.getenv("PLAYWRIGHT_HEADLESS"), default=False),
        browser_storage_state_path=storage_state,
        drafts_dir=drafts_dir,
        action_delay_seconds=float(os.getenv("ACTION_DELAY_SECONDS", "1.5")),
    )

    settings.drafts_dir.mkdir(parents=True, exist_ok=True)
    settings.browser_storage_state_path.parent.mkdir(parents=True, exist_ok=True)
    return settings



def configure_logging() -> None:
    """Configure app-wide logging."""
    logging.basicConfig(
        level=logging.INFO,
        format="%(asctime)s | %(levelname)s | %(name)s | %(message)s",
    )
