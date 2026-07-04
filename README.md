# Aiogram 3 Bot Starter Template

A minimal, scalable starting point for building Telegram bots with
**Aiogram 3**, **asyncio** and **Pydantic Settings**. It has no database, no
Docker, no scheduler, no i18n — but it has the *architecture* an experienced
developer would want on day one: automatic router registration, a startup/
shutdown lifecycle, centralized error handling, and clear places to grow into
services, external API clients, and dozens of keyboards without turning any
single file into a dumping ground.

## Project structure

```
app/
│
├── core/                   # Framework wiring. Nothing feature-specific lives here.
│   ├── config.py            # Pydantic Settings — loads BOT_TOKEN, ADMIN_ID from .env
│   ├── loader.py             # Creates the shared Bot and Dispatcher instances
│   ├── router.py              # Auto-discovers and registers every handler Router
│   ├── commands.py             # Single source of truth for the Telegram command menu
│   ├── startup.py               # Runs on polling start (webhook clear, commands, admin ping)
│   ├── shutdown.py               # Runs on polling stop (admin ping, graceful close)
│   └── errors.py                  # Centralized error handler for the whole Dispatcher
│
├── handlers/                # One Router per feature/command.
│   ├── start.py               # /start command
│   └── help.py                 # /help command
│
├── services/                # Business logic. Keeps handlers thin.
│
├── api/                      # Wrappers for future external integrations
│                              # (OpenAI, payments, weather, ...). Empty by design.
│
├── keyboards/                # Organized so hundreds of keyboards stay manageable.
│   ├── builder.py              # Shared row-layout helpers for reply/inline markups
│   ├── reply/                   # One module per reply keyboard/domain
│   └── inline/                   # One module per inline keyboard/domain
│
├── filters/                  # Custom aiogram BaseFilter subclasses (empty, ready to use)
├── middlewares/               # Custom aiogram BaseMiddleware subclasses (empty, ready to use)
├── states/                     # FSM StatesGroup classes (empty, ready to use)
│
├── utils/                     # Small, framework-agnostic helpers, split by purpose.
│   ├── helpers.py
│   ├── validators.py
│   ├── formatters.py
│   └── constants.py
│
└── main.py                    # Entry point — stays tiny, only wires core/ pieces together
│
.env.example
requirements.txt
README.md
```

### Why each folder exists

- **`core/`** is the only place that knows about `Bot`, `Dispatcher`, and the
  polling lifecycle. If you ever swap how the bot boots (e.g. webhooks
  instead of polling), you touch `core/` only — feature code is untouched.
- **`handlers/`** stays flat and small because routing logic (auto-discovery)
  lives in `core/router.py`, not in `handlers/__init__.py`.
- **`services/`** exists so handlers don't accumulate business logic. A
  handler's job is: parse the update, call a service, reply.
- **`api/`** exists so the first time you need OpenAI/payments/weather, there
  is an obvious, single place to put the client — not scattered across
  handlers or services.
- **`keyboards/`** is split into `reply/` and `inline/` because a real project
  ends up with far more keyboards than commands; a flat file doesn't scale.
- **`utils/`** is split by *kind* of helper (helpers vs validators vs
  formatters vs constants) so files stay small and it's obvious where a new
  function belongs.
- **`filters/`, `middlewares/`, `states/`** are deliberately empty. They are
  not needed by a starter bot, but every real project eventually needs all
  three — having the package already in place removes the "where do I put
  this?" question later.

## Requirements

- Python 3.12
- A Telegram bot token from [@BotFather](https://t.me/BotFather)

## Setup & Run

1. Create and activate a virtual environment:

   ```bash
   python3.12 -m venv venv
   source venv/bin/activate
   ```

2. Install dependencies:

   ```bash
   pip install -r requirements.txt
   ```

3. Copy `.env.example` to `.env` and fill in your bot token:

   ```bash
   cp .env.example .env
   ```

   ```
   BOT_TOKEN=123456:ABC-DEF1234ghIkl-zyx57W2v1u123ew11
   # Optional — enables startup/shutdown admin notifications
   ADMIN_ID=123456789
   ```

4. Run the bot:

   ```bash
   python -m app.main
   ```

On startup the bot clears any webhook, registers its command menu from
`app/core/commands.py`, logs that it's running, and — if `ADMIN_ID` is set —
sends that user a "bot started" message. On shutdown it optionally sends a
"bot is shutting down" message and closes its session cleanly.

## How the pieces fit together (`main.py`)

`app/main.py` stays intentionally tiny — it only wires `core/` modules
together and starts polling:

```python
setup_routers(dp)          # app.core.router   — registers every handler
setup_error_handler(dp)    # app.core.errors   — centralizes error handling
dp.startup.register(on_startup)    # app.core.startup
dp.shutdown.register(on_shutdown)  # app.core.shutdown
await dp.start_polling(bot)
```

No business logic, no feature imports beyond this wiring — if `main.py`
starts growing, that logic belongs in `core/` or a feature package instead.

## How to extend the template

### Add a new handler

1. Create a new file in `app/handlers/`, e.g. `app/handlers/echo.py`:

   ```python
   from aiogram import Router
   from aiogram.types import Message

   router = Router(name="echo")


   @router.message()
   async def echo(message: Message) -> None:
       await message.answer(message.text)
   ```

2. That's it. `app/core/router.py` scans `app/handlers/` on startup and
   registers every module-level `router` it finds automatically — nothing
   else in the project needs to change.

   Module names load in alphabetical order. If you add a catch-all handler
   that must run last (e.g. an "unknown command" fallback), name it so it
   sorts last, such as `zz_fallback.py`.

### Add a new command to the menu

Edit `app/core/commands.py` and add a `BotCommand` entry to `BOT_COMMANDS`.
It will show up in Telegram's command menu on the next startup, and in the
`/help` output, which is generated from the same list.

### Add a new keyboard

Add a module under `app/keyboards/reply/` or `app/keyboards/inline/`, and
build the markup with the shared helpers in `app/keyboards/builder.py`:

```python
# app/keyboards/reply/main_menu.py
from aiogram.types import KeyboardButton

from app.keyboards.builder import build_reply_keyboard


def main_menu():
    return build_reply_keyboard([KeyboardButton(text="Hello")])
```

```python
# app/handlers/start.py
from app.keyboards.reply.main_menu import main_menu

await message.answer("Hi!", reply_markup=main_menu())
```

### Add a middleware

1. Create a class in `app/middlewares/`, e.g. `app/middlewares/throttling.py`,
   subclassing `aiogram.BaseMiddleware`.
2. Register it in `app/main.py`, before `dp.start_polling(bot)`:

   ```python
   from app.middlewares.throttling import ThrottlingMiddleware

   dp.message.middleware(ThrottlingMiddleware())
   ```

### Add a filter

Create a class in `app/filters/`, subclassing `aiogram.filters.BaseFilter`,
and pass it to a handler decorator:

```python
# app/filters/is_admin.py
from aiogram.filters import BaseFilter
from aiogram.types import Message


class IsAdmin(BaseFilter):
    async def __call__(self, message: Message) -> bool:
        return message.from_user.id in (123456789,)
```

```python
@router.message(IsAdmin(), Command("secret"))
async def secret(message: Message) -> None:
    ...
```

### Add FSM (states)

1. Define a states group in `app/states/`, e.g. `app/states/registration.py`:

   ```python
   from aiogram.fsm.state import State, StatesGroup


   class Registration(StatesGroup):
       name = State()
       age = State()
   ```

2. Use `FSMContext` in your handlers as usual. No extra wiring is required —
   aiogram's default `MemoryStorage` is already used by the `Dispatcher` in
   `app/core/loader.py`.

### Add a service

Create a module in `app/services/`, e.g. `app/services/user_service.py`,
with plain async functions, and call it from a handler:

```python
# app/services/greeting_service.py
def build_greeting(name: str) -> str:
    return f"Hello, {name}!"
```

```python
# app/handlers/start.py
from app.services.greeting_service import build_greeting

await message.answer(build_greeting(message.from_user.first_name))
```

### Add an external API client

Create a module in `app/api/`, e.g. `app/api/weather.py`, exposing a small
async interface (a function or thin client class) that wraps the external
HTTP call. Consume it from `services/`, keeping handlers unaware of the
underlying integration:

```python
# app/api/weather.py
import httpx


async def get_temperature(city: str) -> float:
    async with httpx.AsyncClient() as client:
        response = await client.get("https://api.example.com/weather", params={"city": city})
        return response.json()["temp"]
```

### Add error → admin notifications later

`app/core/errors.py` already logs every unhandled exception. To also notify
an administrator, extend `handle_errors`:

```python
from app.core.config import settings
from app.core.loader import bot

async def handle_errors(event: ErrorEvent) -> None:
    logger.exception(...)
    if settings.ADMIN_ID is not None:
        await bot.send_message(settings.ADMIN_ID, f"Error: {event.exception}")
```

### Add a database later

- Add an async driver (e.g. `asyncpg` or `aiosqlite`) to `requirements.txt`.
- Create an `app/db/` package with your connection/session setup.
- Read the connection URL from a new field on `Settings` in
  `app/core/config.py`.
- Have `services/` depend on the database layer — handlers keep calling
  services exactly as before.

### Add SQLAlchemy later

- Add `sqlalchemy` (and an async driver) to `requirements.txt`.
- Create `app/db/models.py` for your ORM models and `app/db/session.py` for
  the async engine/sessionmaker.
- Inject the session into handlers with a middleware
  (`app/middlewares/db.py`) that opens a session per update.

### Add Alembic later

- Add `alembic` to `requirements.txt`.
- Run `alembic init migrations` at the project root.
- Point `sqlalchemy.url` in `alembic.ini` (or `env.py`) at your database URL
  from `app/core/config.py`, and import your models' metadata into `env.py`
  for autogeneration.

### Add a scheduler later

- Add `apscheduler` (or similar) to `requirements.txt`.
- Create the scheduler instance in `app/core/loader.py` alongside `bot` and
  `dp`.
- Start it inside `app/core/startup.py`'s `on_startup`, and schedule jobs
  from services wherever you need them.

### Add an admin module later

- Add a handlers package such as `app/handlers/admin/` with its own Router,
  guarded by an `IsAdmin` filter from `app/filters/`.
- Because `app/core/router.py` discovers routers by scanning
  `app/handlers/`, you may need to extend the discovery to walk
  subpackages, or keep admin handlers as flat modules
  (e.g. `app/handlers/admin_stats.py`) if you don't want to touch
  `core/router.py` at all.

## Design principles

- `core/` owns the framework; every other package owns a slice of the
  product (a feature, a layer of business logic, an integration).
- Adding a handler, keyboard, service, or command should only ever require
  creating a file — not editing a central registry, except for
  `core/commands.py`, which is the intentional single source of truth for
  the command menu.
- Empty packages (`filters/`, `middlewares/`, `states/`, `services/`, `api/`)
  exist so the shape of the project is obvious from day one, without adding
  code that isn't used yet.
