"""Generate LinkedIn posts using Groq (or compatible OpenAI-style endpoint)."""
from __future__ import annotations

import logging

from groq import Groq

logger = logging.getLogger(__name__)


class PostGenerator:
    """LLM-powered generator for concise, LinkedIn-style posts."""

    def __init__(self, api_key: str, model: str) -> None:
        self._api_key = api_key
        self._model = model

    def generate_post(self, prompt: str) -> str:
        """Generate a post with hook, body, and hashtags.

        Falls back to a template when API key is missing or API call fails.
        """
        if not self._api_key:
            logger.warning("GROQ_API_KEY missing; using local fallback template.")
            return self._fallback_post(prompt)

        try:
            client = Groq(api_key=self._api_key)
            completion = client.chat.completions.create(
                model=self._model,
                messages=[
                    {
                        "role": "system",
                        "content": (
                            "You are a LinkedIn content strategist. Generate a professional post "
                            "with: 1) a compelling first-line hook, 2) concise body, "
                            "3) 3-5 relevant hashtags. Keep it under 180 words."
                        ),
                    },
                    {"role": "user", "content": prompt},
                ],
                temperature=0.7,
                max_tokens=400,
            )
            return completion.choices[0].message.content.strip()
        except Exception as exc:  # noqa: BLE001 - robust CLI behavior.
            logger.exception("Post generation failed: %s", exc)
            return self._fallback_post(prompt)

    @staticmethod
    def _fallback_post(prompt: str) -> str:
        return (
            f"What if we approached '{prompt}' differently?\n\n"
            "Here are three practical takeaways you can apply this week:\n"
            "• Start small with a measurable experiment\n"
            "• Document learnings publicly to build trust\n"
            "• Iterate based on real-world feedback\n\n"
            "Curious: how is your team tackling this today?\n\n"
            "#AI #Innovation #Leadership #LinkedIn"
        )
