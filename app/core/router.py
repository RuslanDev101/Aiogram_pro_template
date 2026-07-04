# Discovers every Router defined in app.handlers and registers it on the
# Dispatcher automatically. Adding a new handler module never requires
# touching this file: just create it under app/handlers/ with a module-level
# `router = Router(...)` and it will be picked up.
import importlib
import pkgutil

from aiogram import Dispatcher, Router

import app.handlers as handlers_package


def _discover_handler_routers() -> list[Router]:
    routers: list[Router] = []

    for module_info in sorted(pkgutil.iter_modules(handlers_package.__path__), key=lambda m: m.name):
        module = importlib.import_module(f"{handlers_package.__name__}.{module_info.name}")
        router = getattr(module, "router", None)
        if isinstance(router, Router):
            routers.append(router)

    return routers


def setup_routers(dp: Dispatcher) -> None:
    dp.include_routers(*_discover_handler_routers())
