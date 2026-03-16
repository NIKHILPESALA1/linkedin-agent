"""Routes high-level commands to the appropriate agent capability."""
from __future__ import annotations

from agent.connection_manager import ConnectionManager
from agent.post_generator import PostGenerator
from storage.draft_manager import DraftManager


class DecisionEngine:
    """Thin command router that keeps CLI logic simple and testable."""

    def __init__(
        self,
        connection_manager: ConnectionManager,
        post_generator: PostGenerator,
        draft_manager: DraftManager,
    ) -> None:
        self._connection_manager = connection_manager
        self._post_generator = post_generator
        self._draft_manager = draft_manager

    async def route(self, command: str, prompt: str | None = None):
        """Route command to requested capability."""
        if command == "accept_requests":
            return await self._connection_manager.accept_all_requests()

        if command == "generate_post":
            if not prompt:
                raise ValueError("Prompt is required for generate_post")
            post = self._post_generator.generate_post(prompt)
            path = self._draft_manager.save_draft(post)
            return post, path

        if command == "list_drafts":
            return self._draft_manager.list_drafts()

        raise ValueError(f"Unsupported command: {command}")
