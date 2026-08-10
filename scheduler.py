"""Publishing scheduler for multi-network SMM."""
from __future__ import annotations

import asyncio
from dataclasses import dataclass
from datetime import datetime
from typing import Awaitable, Callable


@dataclass
class ScheduledJob:
    name: str
    cron_hint: str
    handler: Callable[[], Awaitable[None]]


class ContentScheduler:
    def __init__(self) -> None:
        self.jobs: list[ScheduledJob] = []

    def every_hours(self, name: str, hours: int, handler: Callable[[], Awaitable[None]]) -> None:
        self.jobs.append(ScheduledJob(name, f"every {hours}h", handler))

    async def run_forever(self, tick_seconds: int = 3600) -> None:
        while True:
            for job in self.jobs:
                print(f"[{datetime.utcnow().isoformat()}] Running {job.name} ({job.cron_hint})")
                await job.handler()
            await asyncio.sleep(tick_seconds)
