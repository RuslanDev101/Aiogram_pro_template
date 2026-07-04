# Handler for the /help command.
from aiogram import Router
from aiogram.filters import Command
from aiogram.types import Message

from app.core.commands import BOT_COMMANDS

router = Router(name="help")


@router.message(Command("help"))
async def cmd_help(message: Message) -> None:
    command_list = "\n".join(f"/{cmd.command} — {cmd.description}" for cmd in BOT_COMMANDS)
    await message.answer(f"Available commands:\n{command_list}")
