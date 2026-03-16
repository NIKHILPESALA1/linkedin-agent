"""Centralized CSS/XPath selectors used for LinkedIn automation.

Selectors can break when LinkedIn updates UI. Keep them isolated here for easy maintenance.
"""

INVITATIONS_PAGE_URL = "https://www.linkedin.com/mynetwork/invitation-manager/"

# Candidate selectors for Accept buttons in invitation manager.
ACCEPT_BUTTON_SELECTORS = [
    "button[aria-label*='Accept']",
    "button:has-text('Accept')",
    ".invitation-card__action-btn--accept",
]
