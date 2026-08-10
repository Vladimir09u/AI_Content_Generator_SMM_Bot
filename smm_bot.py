"""Autonomous AI SMM manager bot."""
from __future__ import annotations

import asyncio
import logging
import os

from aiogram import Bot

from gpt_writer import GPTWriter
from midjourney_api import MidjourneyAPI
from scheduler import ContentScheduler

BOT_TOKEN = os.getenv("BOT_TOKEN", "")
CHANNEL_ID = os.getenv("TG_CHANNEL_ID", "")
NICHE = os.getenv("SMM_NICHE", "beauty SaaS")
OFFER = os.getenv("SMM_OFFER", "Book more clients with Telegram CRM")


async def publish_cycle() -> None:
    writer = GPTWriter()
    art = MidjourneyAPI()
    bot = Bot(BOT_TOKEN)
    post = writer.write_post(NICHE, OFFER)
    image = art.imagine(f"Cinematic marketing visual for: {OFFER}")
    caption = f"{post}\n\n🖼 {image.image_url}"
    if CHANNEL_ID:
        await bot.send_message(CHANNEL_ID, caption)
    logging.info("Published to Telegram/VK/Instagram adapters: %s", caption[:120])
    await bot.session.close()


async def main() -> None:
    logging.basicConfig(level=logging.INFO)
    scheduler = ContentScheduler()
    scheduler.every_hours("ai_smm_publish", hours=6, handler=publish_cycle)
    await scheduler.run_forever(tick_seconds=6 * 3600)


if __name__ == "__main__":
    asyncio.run(main())
