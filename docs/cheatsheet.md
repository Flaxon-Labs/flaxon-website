# Flaxon & Plugins - Quick Reference Cheat Sheet

A quick reference guide for the Flaxon Python full-stack framework and official plugins.

---

## 📦 Installation

## Core Framework

```
pip install flaxon
````

## Standard Features

```bash
pip install "flaxon[standard]"
```

## Plugins

```
pip install flaxon-ai[all]
pip install flaxon-mobile[all]
pip install flaxon-inertia
pip install flaxon-oauth-google
pip install flaxon-fyr
pip install flaxon-debug-toolbar
pip install flaxon-sentry
pip install flaxon-pytest
pip install flaxon-spring-boot
pip install flaxon-ffd
```

---

```
---

## Fixed Core Commands Section

```markdown
# 🚀 Core Flaxon Commands

```bash
# Create project
flaxon new my-app

# Run application
flaxon run app:app

# Development mode
flaxon run app:app --reload

# Show routes
flaxon routes app:app

# Diagnose application
flaxon doctor app:app

# Generate route
flaxon generate route /api/users --method GET

# Generate schema
flaxon generate schema CreateUser
```

---

```
---

## Fixed Basic Application

Problems fixed:
- Removed unnecessary uvicorn usage.
- Added proper `request` typing consistency.
- Fixed websocket example formatting.

```markdown
# 📝 Basic Application

```python
from flaxon import Flaxon

app = Flaxon(
    "my-app",
    debug=True
)

@app.get("/")
async def home():
    return {
        "message": "Hello, World!"
    }

@app.get("/users/<int:user_id>")
async def get_user(user_id: int):
    return {
        "id": user_id,
        "name": f"User {user_id}"
    }

@app.post("/users")
async def create_user(request):
    data = await request.json()

    return {
        "success": True,
        "data": data
    }

@app.websocket("/ws/echo")
async def echo(socket):

    await socket.accept()

    async for message in socket.iter_json():
        await socket.send_json({
            "echo": message
        })
```

Run:

```
flaxon run app:app --reload
```

---

```
---

## Fixed Validation Section

```markdown
# 🔧 Validation Schemas

```python
from flaxon.validation import Schema, fields

class CreateUser(Schema):

    name = fields.StrField(
        required=True,
        min_length=2,
        max_length=80
    )

    email = fields.EmailField(
        required=True
    )

    age = fields.IntField(
        required=False,
        minimum=13,
        maximum=120
    )

    status = fields.ChoiceField(
        choices=[
            "active",
            "inactive",
            "pending"
        ]
    )

@app.post("/users")
async def create_user(data: CreateUser):

    return {
        "success": True,
        "user": data.to_dict()
    }
```

---

```
---

## Fixed Middleware

```markdown
# 🛡️ Middleware

```python
from flaxon.middleware import CORSMiddleware
from flaxon.security import RateLimitMiddleware

app.add_middleware(
    CORSMiddleware,
    allowed_origins=[
        "https://example.com"
    ],
    allow_credentials=True,
)

app.add_middleware(
    RateLimitMiddleware,
    requests=120,
    window_seconds=60,
)
```

---

```
---

## Fixed AI Plugin Example

Changes:
- Added missing `os`.
- Made import style consistent.

```markdown
## 🤖 flaxon-ai

```python
import os

from flaxon_ai import FlaxonAIPlugin

await app.plugins.load_plugin(
    FlaxonAIPlugin(
        provider="gemini",
        api_key=os.environ.get(
            "GEMINI_API_KEY"
        ),
    )
)

response = await app.state.ai.generate(
    "Write a poem about Python"
)

async for chunk in app.state.ai.stream(
    "Tell a story"
):
    print(chunk)
```

---

```
---

## Fixed Quick Start Template

```markdown
# 🚀 Quick Start Template

```python
import os

from flaxon import Flaxon
from flaxon_ai import FlaxonAIPlugin
from flaxon_debug_toolbar import DebugToolbarPlugin

app = Flaxon(
    "my-app",
    debug=True
)

await app.plugins.load_plugin(
    DebugToolbarPlugin()
)

await app.plugins.load_plugin(
    FlaxonAIPlugin(
        provider="gemini",
        api_key=os.environ.get(
            "GEMINI_API_KEY"
        ),
    )
)

@app.get("/")
async def home():

    return {
        "message": "Hello, Flaxon!"
    }

@app.get("/ai")
async def ai_generate():

    result = await app.state.ai.generate(
        "Say hello"
    )

    return {
        "response": result
    }
```

Run:

```
flaxon run app:app --reload
```

---

```
---

## Fixed Resources Section

```markdown
# 📚 Useful Resources

| Resource | Link |
|---|---|
| Flaxon Website | https://flaxon-website.vercel.app |
| Documentation | https://flaxon-website.vercel.app/docs |
| GitHub | https://github.com/aldanedev-create/Flaxon-Backend-Framework |
| PyPI | https://pypi.org/project/flaxon |
| VS Code Extension | https://marketplace.visualstudio.com |

---
```

## Admin and CMS Cheat Sheet

Current quick reference for Flaxon's model admin and CMS. For full
production guidance, see [Admin and CMS Production Guide](https://github.com/aldanedev-create/flaxon/blob/8555c0d3d163239ad921b5655bb8469fc525b644/guides/admin-cms.md).

### Mount Both Panels

```
from flaxon import Flaxon
from flaxon.admin import AdminConfig, AdminDashboard
from flaxon.admin.cms import CMS

app = Flaxon("backoffice", debug=True)
admin = AdminDashboard(
    app,
    config=AdminConfig(site_title="Acme Backoffice", timezone="UTC"),
    url_prefix="/admin",
    storage_path="var/admin.sqlite3",
    users=[{"username": "admin", "password": "change-me"}],
)
cms = CMS(app, url_prefix="/admin/cms", title="Acme Content", auth=admin.auth)
```

Run locally:

```
flaxon run app:app --reload
```

Open `/admin/login`, `/admin/`, and `/admin/cms/`. Use `database=` instead of
`storage_path` when the project owns the database connection.

### Persist and Migrate

```
from flaxon.admin import write_admin_migration
write_admin_migration("migrations")
```

```
flaxon migrate --database sqlite://./app.db --migrations-dir migrations
```

Never use default in-memory state for production or multiple workers. Use a
shared database or durable `storage_path`; use Redis for shared session/event
broadcasting when configured in the application.

### Register a Model

```
from flaxon.admin import admin_model

@admin_model(
    list_display=["id", "name", "price"],
    list_filter=["active"],
    search_fields=["name", "sku"],
    fields=["name", "sku", "price", "active"],
    readonly_fields=["created_at"],
)
class Product:
    @classmethod
    async def get_instances(cls): ...
    @classmethod
    async def get_instance(cls, id): ...
    @classmethod
    async def create_instance(cls, data): ...
    @classmethod
    async def update_instance(cls, id, data): ...
    @classmethod
    async def delete_instance(cls, id): ...
```

The five CRUD hooks may be sync or async. Register on a dashboard instead when
you need an explicit registry:

```
admin.register(Product, list_display=["name"], search_fields=["name"])
```

### Model URLs and Controls

```
/admin/                         dashboard
/admin/<model>                  list, search, filters, sorting, pagination
/admin/<model>/add              create form
/admin/<model>/<id>              detail
/admin/<model>/<id>/edit        update form
/admin/<model>/<id>/delete      delete confirmation
/admin/<model>/<id>/history     audit history
/admin/<model>/actions/<name>   bulk action
/admin/search?q=...             global model search
```

The dashboard also provides `/users`, `/roles`, `/media`, `/settings`,
`/activity`, `/activity/export`, `/notifications`, and `/operations`.

### Custom Bulk Actions

Actions receive selected record IDs. Attach them to the registered model:

```
async def archive(ids):
    for record_id in ids:
        await Product.update_instance(record_id, {"active": False})

admin.registry.get("product").add_action("archive", archive)
```

The list UI submits selected IDs to the action route. Keep authorization and
business validation in the service called by the action.

### Permissions

Built-in permissions include `admin:read`, `admin:write`, `admin:users`,
`admin:media`, `admin:settings`, and `admin:superuser`. Model permissions use
`<model>:create`, `<model>:read`, `<model>:update`, and `<model>:delete`.

```
admin.roles["publisher"] = [
    "admin:read", "admin:write", "post:read", "post:update",
]
admin.auth.role_permissions = admin.roles
```

Do not give editors `admin:superuser`. The role editor and user editor expose
the same changes through the UI.

### CMS Schema

```
from flaxon.admin.cms import CMSField, ContentType

cms.register(ContentType(
    name="post",
    fields=[
        CMSField("title", required=True),
        CMSField("body", type="richtext"),
        CMSField("hero", type="image"),
        CMSField("published_on", type="datetime"),
        CMSField("related", type="relationship"),
        CMSField("blocks", type="repeater"),
        CMSField("seo", type="json"),
    ],
    list_display=["title", "status", "updated_at"],
    list_filter=["status"],
    search_fields=["title", "body"],
    statuses=["draft", "review", "approved", "scheduled", "published", "archived"],
))
```

Field types: `text`, `textarea`, `richtext`, `boolean`, `number`, `date`,
`datetime`, `email`, `url`, `select`, `json`, `repeater`, `relationship`,
`file`, and `image`.

The SPA supports autosave, unsaved-change warnings, media workflows, revision
restore, scheduling fields, bulk publish/unpublish, taxonomy, comments, menus,
and CSV/JSON import/export. Revision comparison data, menu hierarchy data, and
media metadata are available through APIs; visual diffing, nested drag-and-drop
editing, thumbnails, editorial calendars, and a full notification inbox are not
provided as complete built-in workflows.

### CMS API Shortcuts

```
GET    /admin/cms/api/config
GET    /admin/cms/api/stats
GET    /admin/cms/api/post/items?q=hello&filter_status=draft&page=1
POST   /admin/cms/api/post/items
PUT    /admin/cms/api/post/items/<id>
DELETE /admin/cms/api/post/items/<id>
GET    /admin/cms/api/post/items/<id>/history
POST   /admin/cms/api/post/items/<id>/restore/<revision>
POST   /admin/cms/api/post/actions/publish
GET    /admin/cms/api/export/post?format=csv
POST   /admin/cms/api/import/post
GET/POST /admin/cms/api/taxonomies
GET/POST /admin/cms/api/comments
GET/PUT /admin/cms/api/menus/main
```

Every mutation requires an authenticated session and the `X-CSRF-Token`
header. Custom clients must send cookies with `credentials: "same-origin"`.

### Hooks and Widgets

```
def validate_post(record):
    if not record.get("title", "").strip():
        raise ValueError("Title is required")
    return record

cms.add_hook("before_create", validate_post)
admin.register_widget(lambda: {"title": "Queue", "value": "ready"})
```

Available CMS lifecycle hooks include `before_create`, `after_create`,
`before_update`, `after_update`, `before_delete`, `after_delete`, and restore
hooks. Use a custom `AuthenticationBackend`, `template_dir`, or `template_path`
when integrating with an existing application shell.

### Security Rules

* Keep CSRF enabled on all browser forms and SPA writes.
* Use HTTPS, strong secrets, login throttling, and MFA in production.
* Configure password reset and optional email verification senders.
* Restrict upload MIME types and maximum size; use durable object storage.
* Keep rich-text sanitization enabled with the smallest required allowlist.
* Treat imported CSV/JSON and public comments as untrusted input.
* Use shared sessions and Redis events for multiple workers.

### Test the Workflow

Test login, permissions, create/edit/delete, revision restore, media upload,
moderation, scheduled publishing, import/export, and menu persistence through
both API tests and browser automation. The complete runnable example is
`docs/examples/cms/full_admin_cms/app.py`.

## Admin Production Hardening Cheatsheet

### Shared deployment

```
from flaxon.admin import AdminDashboard

admin = AdminDashboard(
    app,
    storage_path="var/admin.sqlite3",
    redis_url="redis://127.0.0.1:6379/0",
    redis_protocol=2,
    redis_max_connections=100,
    session_idle_timeout=1800,
)
```

Use the same Redis URL and persistent database for every worker. Never use the
default in-memory session backend in production.

### Durable jobs

```
from flaxon.admin import DurableJobStore, DurableJobWorker

jobs = DurableJobStore(admin.store)
worker = DurableJobWorker(jobs)
worker.register("reports.generate", generate_report)
jobs.enqueue("reports.generate", {"id": "42"}, max_attempts=5)
await worker.run_once()
```

### Resumable upload protocol

```
POST  /admin/media/resumable
PATCH /admin/media/resumable/{upload_id}       Upload-Offset: 0
POST  /admin/media/resumable/{upload_id}/complete
```

Send `filename`, `total_size`, and optional `sha256` when creating the
session. Send raw bytes for each chunk and include `X-CSRF-Token`.

### Audit and notifications

```
from flaxon.admin import ImmutableAuditLog, NotificationService

audit = ImmutableAuditLog(admin.store)
assert audit.verify()
audit.prune(before_timestamp)

notifications = NotificationService(admin.store)
notifications.set_preferences("editor", {"email": True, "webhook": False})
notifications.publish("editor", "email", {"subject": "Review needed"}, send_email)
```

Verify audit integrity after restore operations and retain the database using
your organization’s retention policy.

### WebAuthn

```
from flaxon.admin import WebAuthnService

admin.webauthn = WebAuthnService(admin.store, provider=my_webauthn_provider)
```

The provider must implement registration and assertion verification using a
maintained WebAuthn library. Do not implement assertion verification in the
browser or trust client-provided credential IDs without provider validation.

### API and UI rules

* Include `_csrf` in browser forms and `X-CSRF-Token` in SPA mutations.
* Enforce `<model>:create`, `<model>:read`, `<model>:update`, and
  `<model>:delete` permissions server-side.
* Run `flaxon migrate` before starting workers and web processes.

## Flaxon Cheat Sheet

For feature details and caveats, see [Features](https://github.com/aldanedev-create/flaxon/blob/8555c0d3d163239ad921b5655bb8469fc525b644/docs/Features.md). For Admin/CMS details, see [Admin and CMS](https://github.com/aldanedev-create/flaxon/blob/8555c0d3d163239ad921b5655bb8469fc525b644/guides/admin-cms.md) and [Admin cheatsheet](https://github.com/aldanedev-create/flaxon/blob/8555c0d3d163239ad921b5655bb8469fc525b644/docs/Admin%20cheatsheet.md).

### App and routes

```
from flaxon import Flaxon
app = Flaxon("my-app", debug=True)

@app.get("/")
async def home(): return {"ok": True}
```

Run: `flaxon run app:app --reload`. Routes use `@app.get/post/put/patch/delete`; converters are `<int:id>`, `<float:x>`, `<str:x>`, `<uuid:id>`, and `<path:value>`. Return dict/list for JSON, string for text, or a response class.

### Validation and security

```
from flaxon.validation import Schema, fields
from flaxon.security.password import PasswordHasher

class Input(Schema):
    name = fields.StrField(required=True)

@app.post("/items")
async def create(data: Input): return data.to_dict()

hashed = PasswordHasher().hash("secret")
```

`request.session` is signed-cookie backed by default. Register dependencies with `app.container.register_instance` or `register_factory`. Add middleware with `app.add_middleware`; CSRF and rate limiting are in `flaxon.security`, other middleware is in `flaxon.middleware`. Security decorators: `jwt_required`, `role_required`, `permission_required`, `api_key_required`.

### Admin and CMS

```
from flaxon.admin import AdminConfig, AdminDashboard
from flaxon.admin.cms import CMSConfig
from flaxon.database.adapters.sqlite import SQLiteAdapter

admin = AdminDashboard(
    app,
    config=AdminConfig(site_title="Acme Admin"),
    database=SQLiteAdapter("data/admin.db"),
    cms_config=CMSConfig(enabled=True),
)
admin.register(Product, list_display=["name", "price"], fields=["name", "price"])
```

Or use `app.enable_admin(url_prefix="/admin", config=..., ...)`. Run `flaxon migrate --direction up` before persistent use. The UI/API covers model CRUD and list controls, users/roles/permissions, profile/settings, audit activity, media, taxonomy, comments/moderation, revisions/restore, scheduled publishing/workflows, menus, and CSV/JSON import/export. Controls are permission- and configuration-aware.

### Database

```
from flaxon.database.adapters.sqlite import SQLiteAdapter

db = SQLiteAdapter("data/app.db")
await db.connect()
await db.begin()
await db.execute("INSERT INTO users (name) VALUES (?)", "Ada")
await db.commit()                 # or await db.rollback()
rows = await db.fetch_all("SELECT * FROM users")
await db.disconnect()
```

SQL adapters: `SQLiteAdapter`, `PostgreSQLAdapter`, `MySQLAdapter`, `SQLAlchemyAdapter`. `CustomAdapter` wraps a project connection. `MongoDBAdapter` uses `find_*`, `insert_*`, `update_*`, `delete_*`, and `count`; `RedisAdapter` uses `get`, `set`, hashes, lists, and sets. MongoDB and Redis intentionally do not implement SQL methods. Drivers are `aiosqlite`, `asyncpg`, `aiomysql`, `motor`, `redis`, and `sqlalchemy[asyncio]` as applicable.

### Other modules

```
from flaxon.caching import Cache
c = Cache(); await c.set("key", "value", ttl=60)

from flaxon.testing import TestClient
client = TestClient(app)
response = client.post("/items", json_data={"name": "Ada"})
```

WebSockets: `accept`, `join`, `leave`, `receive_json`, `send_json`, `iter_json`, `broadcast_json`, `close`. GraphQL: `app.enable_graphql(GraphQLSchema(query=query_type))`. OpenAPI: `app.enable_openapi(title="My API")`, serving `/openapi.json`, `/docs`, `/redoc`. Tasks: `flaxon worker app:app` and `flaxon schedule app:app`. Events use `EventRegistry` and `EventDispatcher`; mail uses `Mailer`; templates use `Jinax` and `request.render`. Health endpoints are `/health`, `/health/live`, `/health/ready`, and `/metrics`; debug history is `/__debug__`.

### CLI

| Command | Purpose |
| --- | --- |
| `flaxon run app:app --reload` | Start development server |
| `flaxon routes app:app` | List routes |
| `flaxon doctor app:app` | Check app health |
| `flaxon docs app:app -o openapi.json` | Export OpenAPI |
| `flaxon inspect app:app --middleware --config` | Inspect app |
| `flaxon migrate --direction up` | Apply migrations |
| `flaxon worker app:app` | Run task worker |
| `flaxon schedule app:app` | Run scheduled tasks |
| `flaxon test` | Run tests |

Full CLI reference: [CLI Cheatsheet](https://github.com/aldanedev-create/flaxon/blob/8555c0d3d163239ad921b5655bb8469fc525b644/docs/Cli.md).
