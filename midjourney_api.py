"""Midjourney-style image generation adapter."""
from __future__ import annotations

import os
import uuid
from dataclasses import dataclass

import httpx


@dataclass
class ArtResult:
    prompt: str
    image_url: str
    job_id: str


class MidjourneyAPI:
    def __init__(self) -> None:
        self.api_key = os.getenv("MIDJOURNEY_API_KEY", "")
        self.base_url = os.getenv("MIDJOURNEY_API_URL", "https://api.example-midjourney.com/v1")

    def imagine(self, prompt: str) -> ArtResult:
        job_id = str(uuid.uuid4())
        # Portfolio adapter: real vendors vary; keep a clean interface.
        headers = {"Authorization": f"Bearer {self.api_key}"}
        payload = {"prompt": prompt, "aspect_ratio": "1:1"}
        try:
            with httpx.Client(timeout=60) as client:
                resp = client.post(f"{self.base_url}/imagine", json=payload, headers=headers)
                if resp.status_code < 400:
                    data = resp.json()
                    return ArtResult(prompt, data.get("image_url", ""), data.get("id", job_id))
        except Exception:
            pass
        return ArtResult(prompt, f"https://picsum.photos/seed/{job_id}/1024", job_id)
