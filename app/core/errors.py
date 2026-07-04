# Centralized error handling for the whole Dispatcher. Any exception raised
# by a handler ends up here instead of crashing polling or being silently
# swallowed. To notify an administrator later, send a message to
# settings.ADMIN_ID from inside handle_errors.
import logging

from aiogram import Dispatcher
from aiogram.types import ErrorEvent

logger = logging.getLogger(__name__)


async def handle_errors(event: ErrorEvent) -> None:
    logger.exception(
        "Update %s caused an error: %s",
        event.update.update_id,
        event.exception,
    )


def setup_error_handler(dp: Dispatcher) -> None:
    dp.errors.register(handle_errors)
