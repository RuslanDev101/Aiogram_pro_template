# Runs once when polling stops: optionally notifies the administrator and
# closes the bot's HTTP session gracefully.
import logging

from aiogram import Bot

from app.core.config import settings

logger = logging.getLogger(__name__)


async def on_shutdown(bot: Bot) -> None:
    if settings.ADMIN_ID is not None:
        try:
            await bot.send_message(settings.ADMIN_ID, "Bot is shutting down.")
        except Exception:
            logger.warning("Could not notify administrator on shutdown", exc_info=True)

    await bot.session.close()
    logger.info("Bot stopped.")
