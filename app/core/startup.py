# Runs once when polling starts: clears webhooks, registers the command
# menu, logs a startup message and optionally notifies the administrator.
import logging

from aiogram import Bot

from app.core.commands import set_bot_commands
from app.core.config import settings

logger = logging.getLogger(__name__)


async def on_startup(bot: Bot) -> None:
    await bot.delete_webhook(drop_pending_updates=True)
    await set_bot_commands(bot)

    bot_info = await bot.get_me()
    logger.info("Bot started as @%s (id=%s)", bot_info.username, bot_info.id)

    if settings.ADMIN_ID is not None:
        try:
            await bot.send_message(settings.ADMIN_ID, f"Bot @{bot_info.username} started.")
        except Exception:
            logger.warning("Could not notify administrator on startup", exc_info=True)
