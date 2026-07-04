# Shared keyboard-construction helpers used by both reply/ and inline/
# keyboards, so button-layout logic isn't duplicated in every keyboard file.
from aiogram.types import InlineKeyboardButton, InlineKeyboardMarkup, KeyboardButton, ReplyKeyboardMarkup
from aiogram.utils.keyboard import InlineKeyboardBuilder, ReplyKeyboardBuilder


def build_inline_keyboard(buttons: list[InlineKeyboardButton], row_width: int = 2) -> InlineKeyboardMarkup:
    builder = InlineKeyboardBuilder()
    builder.add(*buttons)
    builder.adjust(row_width)
    return builder.as_markup()


def build_reply_keyboard(
    buttons: list[KeyboardButton],
    row_width: int = 2,
    resize_keyboard: bool = True,
) -> ReplyKeyboardMarkup:
    builder = ReplyKeyboardBuilder()
    builder.add(*buttons)
    builder.adjust(row_width)
    return builder.as_markup(resize_keyboard=resize_keyboard)
