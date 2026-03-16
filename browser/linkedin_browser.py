"""Playwright browser wrapper for persistent LinkedIn sessions."""
from __future__ import annotations

import logging
from dataclasses import dataclass
from pathlib import Path

from playwright.async_api import BrowserContext, Page, Playwright, async_playwright

logger = logging.getLogger(__name__)


@dataclass
class BrowserConfig:
    headless: bool
    storage_state_path: Path


class LinkedInBrowser:
    """Manage Playwright context with persistent storage state for manual login reuse."""

    def __init__(self, config: BrowserConfig) -> None:
        self._config = config
        self._playwright: Playwright | None = None
        self._context: BrowserContext | None = None

    async def __aenter__(self) -> "LinkedInBrowser":
        self._playwright = await async_playwright().start()

        browser = await self._playwright.chromium.launch(headless=self._config.headless)

        context_kwargs = {}
        if self._config.storage_state_path.exists():
            context_kwargs["storage_state"] = str(self._config.storage_state_path)
            logger.info("Loaded existing browser session from %s", self._config.storage_state_path)

        self._context = await browser.new_context(**context_kwargs)
        return self

    async def __aexit__(self, exc_type, exc, tb) -> None:
        if self._context is not None:
            await self._context.storage_state(path=str(self._config.storage_state_path))
            logger.info("Saved browser session to %s", self._config.storage_state_path)
            await self._context.close()

        if self._playwright is not None:
            await self._playwright.stop()

    async def new_page(self) -> Page:
        """Create and return a fresh page in the active context."""
        if self._context is None:
            raise RuntimeError("Browser context is not initialized. Use async context manager.")
        return await self._context.new_page()
