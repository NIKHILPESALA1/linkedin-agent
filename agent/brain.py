"""Application composition root for the LinkedIn autonomous agent."""
from __future__ import annotations

from agent.connection_manager import ConnectionManager
from agent.decision_engine import DecisionEngine
from agent.post_generator import PostGenerator
from browser.linkedin_browser import BrowserConfig, LinkedInBrowser
from config.settings import Settings
from storage.draft_manager import DraftManager


class AgentBrain:
    """Build runtime components and expose command handlers."""

    def __init__(self, settings: Settings) -> None:
        self._settings = settings

    def build_browser(self) -> LinkedInBrowser:
        return LinkedInBrowser(
            BrowserConfig(
                headless=self._settings.playwright_headless,
                storage_state_path=self._settings.browser_storage_state_path,
            )
        )

    def build_decision_engine(self, browser: LinkedInBrowser) -> DecisionEngine:
        connection_manager = ConnectionManager(
            browser=browser,
            action_delay_seconds=self._settings.action_delay_seconds,
        )
        post_generator = PostGenerator(
            api_key=self._settings.groq_api_key,
            model=self._settings.groq_model,
        )
        draft_manager = DraftManager(self._settings.drafts_dir)

        return DecisionEngine(
            connection_manager=connection_manager,
            post_generator=post_generator,
            draft_manager=draft_manager,
        )
