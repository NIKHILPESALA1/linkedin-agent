"""Main executable for the Autonomous LinkedIn Agent CLI."""
from __future__ import annotations

import asyncio
import logging

from agent.brain import AgentBrain
from cli.interface import build_parser
from config.settings import configure_logging, load_settings

logger = logging.getLogger(__name__)


async def _run() -> None:
    parser = build_parser()
    args = parser.parse_args()

    settings = load_settings()
    brain = AgentBrain(settings)

    if args.command == "accept":
        async with brain.build_browser() as browser:
            engine = brain.build_decision_engine(browser)
            accepted = await engine.route("accept_requests")
            print(f"Accepted {accepted} connection request(s).")
        return

    # Non-browser actions still create a browser handle for dependency consistency,
    # but we never enter browser context.
    dummy_browser = brain.build_browser()
    engine = brain.build_decision_engine(dummy_browser)

    if args.command == "post":
        post, path = await engine.route("generate_post", prompt=args.prompt)
        print("\nGenerated Post:\n")
        print(post)
        print(f"\nSaved draft: {path}")
        return

    if args.command == "drafts":
        drafts = await engine.route("list_drafts")
        if not drafts:
            print("No drafts found.")
            return

        print("Saved drafts:")
        for draft in drafts:
            print(f"- {draft}")
        return

    raise ValueError(f"Unknown command: {args.command}")


if __name__ == "__main__":
    configure_logging()
    try:
        asyncio.run(_run())
    except Exception as exc:  # noqa: BLE001
        logger.exception("Fatal error: %s", exc)
        raise
