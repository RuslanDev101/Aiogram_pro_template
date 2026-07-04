# Entry point: wires the core pieces together and starts polling.
import asyncio
import logging

from app.core.errors import setup_error_handler
from app.core.loader import bot, dp
from app.core.router import setup_routers
from app.core.shutdown import on_shutdown
from app.core.startup import on_startup


async def main() -> None:
    logging.basicConfig(level=logging.INFO)

    setup_routers(dp)
    setup_error_handler(dp)

    dp.startup.register(on_startup)
    dp.shutdown.register(on_shutdown)

    await dp.start_polling(bot)


if __name__ == "__main__":
    asyncio.run(main())
