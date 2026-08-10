"""ChatGPT copywriter for SMM posts."""
from __future__ import annotations

import os

from openai import OpenAI


class GPTWriter:
    def __init__(self) -> None:
        self.client = OpenAI(api_key=os.getenv("OPENAI_API_KEY", ""))
        self.model = os.getenv("OPENAI_MODEL", "gpt-4o")

    def write_post(self, niche: str, offer: str, tone: str = "premium persuasive") -> str:
        prompt = (
            f"Write a high-converting social post for niche '{niche}'. "
            f"Offer: {offer}. Tone: {tone}. Include a hook, value, CTA. Under 120 words."
        )
        completion = self.client.chat.completions.create(
            model=self.model,
            messages=[{"role": "user", "content": prompt}],
            temperature=0.8,
        )
        return completion.choices[0].message.content or ""
