# Application API

For generated projects, use the shared `settings.py`, `Flaxon.from_settings()`,
explicit mounts in `app.py`, and `management.py` workflow. See [ORM and project management](../guides/orm.html)
for Python migrations, model registration, permission hooks, relationship editing,
and Admin/CMS metadata storage. Backend-only and legacy adapter examples remain supported.

## Flaxon

The main application class.

---

## Constructor

```
Flaxon(
    name: str,
    *,
    debug: bool | None = None,
    config: dict[str, Any] | None = None,
    openapi: bool | dict[str, Any] = False
)
```

### Parameters

| Parameter | Type | Description |
| --- | --- | --- |
| `name` | `str` | Application name |
| `debug` | `bool \| None` | Enable debug mode |
| `config` | `dict[str, Any] \| None` | Configuration dictionary |
| `openapi` | `bool \| dict[str, Any]` | Enable automatic OpenAPI, Swagger UI, and ReDoc. A mapping supplies `enable_openapi()` options. |

---

## Routing Methods

## route

```
route(
    path: str,
    *,
    methods: set[str] | list[str] | tuple[str, ...] = ("GET",),
    name: str | None = None,
    summary: str | None = None,
    description: str | None = None,
    tags: list[str] | None = None,
    operation_id: str | None = None,
    responses: dict[str | int, Any] | None = None,
    deprecated: bool = False,
    security: list[dict[str, list[str]]] | None = None
) -> Callable
```

Register a route with custom HTTP methods.

The `get`, `post`, `put`, `patch`, and `delete` helpers accept the same
OpenAPI metadata: `summary`, `description`, `tags`, `operation_id`,
`responses`, `deprecated`, and `security`.

See the [OpenAPI guide](../guides/openapi.html) for query parameters, schemas,
guards, and CLI validation.

---

## get

```
get(
    path: str,
    *,
    name: str | None = None
) -> Callable
```

Register a GET route.

---

## post

```
post(
    path: str,
    *,
    name: str | None = None
) -> Callable
```

Register a POST route.

---

## put

```
put(
    path: str,
    *,
    name: str | None = None
) -> Callable
```

Register a PUT route.

---

## patch

```
patch(
    path: str,
    *,
    name: str | None = None
) -> Callable
```

Register a PATCH route.

---

## delete

```
delete(
    path: str,
    *,
    name: str | None = None
) -> Callable
```

Register a DELETE route.

---

## head

```
head(
    path: str,
    *,
    name: str | None = None
) -> Callable
```

Register a HEAD route.

---

## options

```
options(
    path: str,
    *,
    name: str | None = None
) -> Callable
```

Register an OPTIONS route.

---

## websocket

```
websocket(
    path: str,
    *,
    name: str | None = None
) -> Callable
```

Register a WebSocket route.

---

## include\_router

```
include_router(router: Router, prefix: str | None = None) -> None
```

Include routes from another router, optionally applying a mount prefix.

---

## url\_for

```
url_for(
    name: str,
    **params: Any
) -> str
```

Generate a URL for a named route.

---

## OpenAPI Methods

## enable\_openapi

```
enable_openapi(
    title: str = "Flaxon API",
    version: str = "1.0.0",
    description: str | None = None,
    openapi_url: str = "/openapi.json",
    docs_url: str | None = "/docs",
    redoc_url: str | None = "/redoc",
    include_internal: bool = False,
    docs_guard: Callable[[Request], Any] | None = None,
    protect_docs: bool = False,
    persist_authorization: bool = False,
    swagger_asset_url: str | None = None,
    redoc_asset_url: str | None = None,
) -> Any
```

Register the generated OpenAPI JSON endpoint and interactive Swagger UI and
ReDoc pages. By default (`swagger_asset_url=None`, `redoc_asset_url=None`) Flaxon
serves the Swagger UI and ReDoc files that ship with it, so both pages work
offline; pass a URL to use your own copy. This is equivalent to passing `openapi=True` or an options mapping
to the constructor. See the [OpenAPI guide](../guides/openapi.html).

---

## Middleware Methods

## add\_middleware

```
add_middleware(
    middleware_class: type[Any],
    **options: Any
) -> None
```

Add middleware to the application.

---

## ASGI Mounting

## mount\_asgi

```
mount_asgi(path: str, app: Any) -> None
```

Mount a foreign ASGI application such as FastAPI, Django ASGI, or an
integration adapter under a path prefix. The mounted application owns its
internal routing and protocol handling.

---

## Template Methods

## use\_templates

```
use_templates(engine: Any) -> None
```

Configure Jinax template engine.

---

## Lifecycle Methods

## on\_startup

```
on_startup(
    callback: Callable[..., Any]
) -> Callable[..., Any]
```

Register a startup callback.

---

## on\_shutdown

```
on_shutdown(
    callback: Callable[..., Any]
) -> Callable[..., Any]
```

Register a shutdown callback.

---

## add\_lifespan\_context

```
add_lifespan_context(
    factory: Callable[[], AbstractAsyncContextManager[Any]]
) -> Callable[[], AbstractAsyncContextManager[Any]]
```

Register an async context manager for a mounted ASGI application's startup and
shutdown lifecycle. Contexts are entered before startup callbacks and exited
after shutdown callbacks. FastMCP integrations use this method to initialize
and close MCP session managers correctly.

---

## Server Methods

## run

```
run(
    host: str = "127.0.0.1",
    port: int = 8000,
    *,
    reload: bool = False,
    workers: int = 1
) -> None
```

Run the application using Uvicorn.

---

## Properties

## routes

```
@property
def routes(self) -> list[Any]
```

Get all registered HTTP routes.

---

## websocket\_routes

```
@property
def websocket_routes(self) -> list[Any]
```

Get all registered WebSocket routes.

---

## state

```
@property
def state(self) -> State
```

Get the application state container.

---

## config

```
@property
def config(self) -> Config
```

Get the application configuration.

---

## debug

```
@property
def debug(self) -> bool
```

Check if debug mode is enabled.

---

## name

```
@property
def name(self) -> str
```

Get the application name.

---

## Config

Configuration container.

---

## Constructor

```
Config(
    values: Mapping[str, Any] | None = None,
    *,
    prefix: str = "FLAXON_"
)
```

---

## Config Methods

## get\_env

```
get_env() -> str
```

Get the current environment name.

---

## is\_development

```
is_development() -> bool
```

Check if the environment is development.

---

## is\_testing

```
is_testing() -> bool
```

Check if the environment is testing.

---

## is\_staging

```
is_staging() -> bool
```

Check if the environment is staging.

---

## is\_production

```
is_production() -> bool
```

Check if the environment is production.

---

## is\_debug

```
is_debug() -> bool
```

Check if debug mode is enabled.

---

## get\_secret\_key

```
get_secret_key() -> str | None
```

Get the secret key.

---

## get\_allowed\_hosts

```
get_allowed_hosts() -> list[str]
```

Get the list of allowed hosts.

---

## get\_max\_body\_size

```
get_max_body_size() -> int
```

Get the maximum body size in bytes.

---

## to\_dict

```
to_dict() -> dict[str, Any]
```

Convert configuration to a plain dictionary.

---

## State

Application state container.

---

## State Methods

## get

```
get(
    name: str,
    default: Any = None
) -> Any
```

Get a state attribute with a default value.

---

## setdefault

```
setdefault(
    name: str,
    default: Any
) -> Any
```

Set a state attribute if it does not already exist.

---

## update

```
update(
    **kwargs: Any
) -> None
```

Update state with multiple attributes.

---

## to\_dict

```
to_dict() -> dict[str, Any]
```

Convert state to a dictionary.

---

## clear

```
clear() -> None
```

Clear all state attributes.

## Use this capability in a full-stack app

Flaxon serves Python APIs and Teloce interfaces in one project. Keep validation,
authorization and privileged operations on the server; components call those
endpoints and present their results. Follow the [full-stack lessons](../fullstack/index.html)
and [Teloce integration reference](teloce.html) to connect this capability
to pages, components and application modules.
