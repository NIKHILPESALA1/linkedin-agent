"""Local draft persistence for generated LinkedIn posts."""
from __future__ import annotations

from datetime import datetime
from pathlib import Path


class DraftManager:
    """Handles saving and listing markdown drafts in local storage."""

    def __init__(self, drafts_dir: Path) -> None:
        self._drafts_dir = drafts_dir
        self._drafts_dir.mkdir(parents=True, exist_ok=True)

    def save_draft(self, content: str) -> Path:
        """Save content into a timestamped markdown file and return the file path."""
        timestamp = datetime.now().strftime("%Y%m%d_%H%M%S")
        draft_path = self._drafts_dir / f"post_{timestamp}.md"
        draft_path.write_text(content.strip() + "\n", encoding="utf-8")
        return draft_path

    def list_drafts(self) -> list[Path]:
        """List available drafts sorted newest first."""
        return sorted(self._drafts_dir.glob("post_*.md"), reverse=True)
