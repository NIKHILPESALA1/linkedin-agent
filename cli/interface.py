"""CLI entrypoints for running agent actions."""
from __future__ import annotations

import argparse


def build_parser() -> argparse.ArgumentParser:
    parser = argparse.ArgumentParser(description="Autonomous LinkedIn Agent")

    subparsers = parser.add_subparsers(dest="command", required=True)

    subparsers.add_parser("accept", help="Accept pending LinkedIn connection requests")

    post_parser = subparsers.add_parser("post", help="Generate a LinkedIn post draft")
    post_parser.add_argument("prompt", type=str, help="Prompt topic for post generation")

    subparsers.add_parser("drafts", help="List saved post drafts")

    return parser
