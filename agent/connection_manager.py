"""Automates accepting incoming LinkedIn connection invitations."""
from __future__ import annotations

import asyncio
import logging

from browser.linkedin_browser import LinkedInBrowser
from browser.selectors import ACCEPT_BUTTON_SELECTORS, INVITATIONS_PAGE_URL

logger = logging.getLogger(__name__)


class ConnectionManager:
    """Handle invitation page navigation and accept action loops."""

    def __init__(self, browser: LinkedInBrowser, action_delay_seconds: float = 1.5) -> None:
        self._browser = browser
        self._action_delay_seconds = action_delay_seconds

    async def accept_all_requests(self) -> int:
        """Accept all visible connection requests and return accepted count."""
        accepted_count = 0
        page = await self._browser.new_page()

        try:
            await page.goto(INVITATIONS_PAGE_URL, wait_until="domcontentloaded")
            await self._ensure_logged_in(page)
            await page.wait_for_timeout(2000)

            while True:
                button = await self._find_accept_button(page)
                if button is None:
                    break

                await button.click()
                accepted_count += 1
                logger.info("Accepted request #%s", accepted_count)
                await asyncio.sleep(self._action_delay_seconds)

            logger.info("No more visible invitations to accept.")
            return accepted_count
        finally:
            await page.close()

    async def _ensure_logged_in(self, page) -> None:
        """Keep browser open for manual login when LinkedIn redirects to auth pages."""
        current_url = page.url.lower()
        if "linkedin.com/login" in current_url or "linkedin.com/checkpoint" in current_url:
            print(
                "LinkedIn login required. Complete login in the opened browser window. "
                "Waiting up to 5 minutes..."
            )

            await page.wait_for_url(
                "**/mynetwork/invitation-manager/**",
                timeout=300_000,
            )
            logger.info("Login detected. Continuing invitation processing.")

    async def _find_accept_button(self, page):
        for selector in ACCEPT_BUTTON_SELECTORS:
            locator = page.locator(selector).first
            if await locator.count() > 0 and await locator.is_visible():
                return locator
        return None
