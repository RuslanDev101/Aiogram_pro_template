# Handlers package: each module defines its own `router = Router(...)`.
# Routers are discovered and registered automatically by
# app.core.router.setup_routers — creating a file and defining a router in
# it is the only step required to wire up a new handler.
#
# Module names are loaded in alphabetical order. If you add a catch-all
# handler that must run last, name it so it sorts last (e.g. zz_fallback.py).
