# Single source of truth for the bot's Telegram command menu.
# Add a new command here and it will appear in the menu automatically on
# the next startup — no other file needs to change.
from aiogram import Bot
from aiogram.types import BotCommand

BOT_COMMANDS = [
    BotCommand(command="start", description="Start the bot"),
    BotCommand(command="help", description="Show help information"),
]


async def set_bot_commands(bot: Bot) -> None:
    await bot.set_my_commands(BOT_COMMANDS)
