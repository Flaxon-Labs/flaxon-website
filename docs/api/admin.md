# Admin API Reference

For generated projects, use the shared `settings.py`, `Flaxon.from_settings()`,
explicit mounts in `app.py`, and `management.py` workflow. See [ORM and project management](../guides/orm.html)
for Python migrations, model registration, permission hooks, relationship editing,
and Admin/CMS metadata storage. Backend-only and legacy adapter examples remain supported.

## Admin Dashboard

```python
AdminDashboard(self, app: Any, config: AdminConfig | None=None, url_prefix: str='/admin', template_dir: str | None=None, registry: Registry | None=None, users: list[dict[str, Any]] | None=None, auth_backend: Any | None=None, upload_dir: str='uploads', store: AdminStore | None=None, storage_path: str | None=None, redis_url: str | None=None, database: Any | None=None, password_reset_sender: Any | None=None, email_verification_sender: Any | None=None, require_email_verification: bool=False, max_upload_size: int=10 * 1024 * 1024, allowed_upload_types: set[str] | None=None, media_storage: Any | None=None, redis_protocol: int=2, redis_max_connections: int=100, thumbnail_sync_limit: int=2 * 1024 * 1024, session_idle_timeout: int | None=None, media_scanner: Any | None=None, media_retention_days: int=365, webauthn_provider: Any | None=None, permission_provider: AuthorizationProvider | None=None, strict_permissions: bool=False, max_image_dimensions: tuple[int, int]=(10000, 10000), password_hasher: PasswordHasher | None=None, microservices: bool | dict[str, Any]=True, cookie_secure: bool | None=None, session_bound_csrf: bool=False)
```

Admin dashboard implementation for the admin subsystem.

[View implementation](https://github.com/aldanedev-create/flaxon/blob/8555c0d3d163239ad921b5655bb8469fc525b644/src/flaxon/admin/dashboard.py#L63)

Public methods and properties

#### `extension_bundle_url`

```python
def extension_bundle_url(self) -> str
```

Return the URL of the extension bundle, or an empty string when unused.

#### `register_extension`

```python
def register_extension(self, extension: Any) -> Any
```

Register a Teloce admin extension and its contributions immediately.

#### `load_extensions`

```python
def load_extensions(self, *, include: Any=None) -> list[Any]
```

Discover installed `flaxon-admin-*` extensions and register them.

#### `extension_bundle`

```python
async def extension_bundle(self, request: Request) -> Response
```

Serve the ES module that mounts every registered component.

#### `extension_asset`

```python
async def extension_asset(self, request: Request, filename: str) -> Response
```

Serve one compiled component as JavaScript.

#### `register`

```python
def register(self, model: Any, **options: Any) -> None
```

Register a model with the dashboard's registry.

#### `register_widget`

```python
def register_widget(self, widget: Any) -> Any
```

Register the widget.

#### `register_metric`

```python
def register_metric(self, metric: Metric, *, placement: str='dashboard') -> Metric
```

Register a metric card.

`placement` is `"dashboard"` for the index page or a registered
model name for that model's change-list page. Registration is
additive and never changes the metric object returned to the caller.

#### `invalidate_metrics`

```python
def invalidate_metrics(self, prefix: str | None=None) -> int
```

Invalidate cached metric results (optionally by card-key prefix).

#### `register_permission`

```python
def register_permission(self, key: str, label: str, category: str='Custom', description: str='', *, dangerous: bool=False) -> Any
```

Register an application capability for the role editor.

#### `permission_for_action`

```python
def permission_for_action(self, model_name: str, action: str) -> str
```

Return and lazily register a model action capability.

#### `add_view`

```python
def add_view(self, view: Any, name: str, *, url: str | None=None, category: str='Custom', icon: str='fa-puzzle-piece', methods: set[str] | None=None, permission: str='admin.view_dashboard') -> Any
```

Register a Flask-Admin-style custom page and navigation item.

The page is protected by `permission` before the callback runs. The
callback may still perform additional object-level authorization.

#### `mount_module`

```python
def mount_module(self, module: Any, *, prefix: str | None=None, name: str | None=None, navigation: list[dict[str, Any]] | None=None) -> Any
```

Mount a normal :class:`FlaxonModule` as an Admin extension.

The module keeps its own routes, hooks, templates, static assets and
dependencies. Admin only supplies the mount boundary and optional
navigation metadata, so extension code does not need to reach into
Admin internals or query another service's database.

#### `add_hook`

```python
def add_hook(self, name: str, callback: Any) -> Any
```

Add the hook.

#### `run_hook`

```python
def run_hook(self, name: str, value: Any) -> Any
```

Perform the run hook operation for admin dashboard.

#### `unregister`

```python
def unregister(self, model: Any) -> None
```

Unregister a model from the dashboard's registry.

#### `navigation_user`

```python
def navigation_user(self) -> Any
```

Current request's staff identity, including views with sparse contexts.

#### `impersonation_banner`

```python
def impersonation_banner(self) -> dict[str, Any] | None
```

Return the active impersonation banner for the current request.

#### `can_access_model`

```python
def can_access_model(self, user: Any, model_name: str, action: str='read') -> bool
```

Return whether a template or extension may show a model action.

#### `index`

```python
async def index(self, request: Request) -> Response
```

Perform the index operation for admin dashboard.

#### `list_view`

```python
async def list_view(self, request: Request, model_name: str) -> Response
```

Render the list page for the current request.

#### `model_add_view`

```python
async def model_add_view(self, request: Request, model_name: str) -> Response
```

Render the model add page for the current request.

#### `detail_view`

```python
async def detail_view(self, request: Request, model_name: str, object_id: str) -> Response
```

Render the detail page for the current request.

#### `edit_view`

```python
async def edit_view(self, request: Request, model_name: str, object_id: str) -> Response
```

Render the edit page for the current request.

#### `delete_view`

```python
async def delete_view(self, request: Request, model_name: str, object_id: str) -> Response
```

Render the delete page for the current request.

#### `register_action`

```python
def register_action(self, action: Any, model: Any | None=None) -> Any
```

Register a class-based :class:`~flaxon.admin.actions.Action`.

The action is tracked by name for background execution and attached to
`model` (when given) so it appears in that model's action selector.
Legacy callable actions are unaffected.

#### `run_action_job`

```python
async def run_action_job(self, payload: dict[str, Any]) -> dict[str, Any]
```

Execute a queued action without an HTTP request (background path).

#### `model_action`

```python
async def model_action(self, request: Request, model_name: str, action_name: str) -> Response
```

Perform the model action operation for admin dashboard.

#### `record_activity`

```python
def record_activity(self, action: str, resource: str, request: Request, record_id: str | None=None, **details: Any) -> None
```

Record the activity.

#### `csrf_token`

```python
def csrf_token(self) -> str
```

Perform the csrf token operation for admin dashboard.

#### `validate_csrf`

```python
def validate_csrf(self, data: dict[str, Any]) -> dict[str, Any]
```

Validate the csrf.

#### `login`

```python
async def login(self, request: Request) -> Response
```

Establish an authenticated session for the supplied credentials.

#### `logout`

```python
async def logout(self, request: Request) -> Response
```

End the current authenticated session.

Only POST with a valid CSRF token ends the session, so a third-party page cannot log an
administrator out with a cross-site GET (image tag, link prefetch, redirect).

#### `password_reset`

```python
async def password_reset(self, request: Request) -> Response
```

Perform the password reset operation for admin dashboard.

#### `verify_email`

```python
async def verify_email(self, request: Request) -> Response
```

Verify the email.

#### `profile`

```python
async def profile(self, request: Request) -> Response
```

Perform the profile operation for admin dashboard.

#### `users_view`

```python
async def users_view(self, request: Request) -> Response
```

Render the users page for the current request.

#### `roles_view`

```python
async def roles_view(self, request: Request) -> Response
```

Render the roles page for the current request.

#### `user_api`

```python
async def user_api(self, request: Request, username: str) -> Response
```

Perform the user api operation for admin dashboard.

#### `media_view`

```python
async def media_view(self, request: Request) -> Response
```

Render the media page for the current request.

#### `resumable_media`

```python
async def resumable_media(self, request: Request, upload_id: str | None=None) -> Response
```

Perform the resumable media operation for admin dashboard.

#### `media_folders_api`

```python
async def media_folders_api(self, request: Request) -> Response
```

Perform the media folders api operation for admin dashboard.

#### `media_bulk_api`

```python
async def media_bulk_api(self, request: Request) -> Response
```

Apply an explicit action to selected media records.

#### `media_signed_url`

```python
async def media_signed_url(self, request: Request, filename: str) -> Response
```

Perform the media signed url operation for admin dashboard.

#### `media_api`

```python
async def media_api(self, request: Request, filename: str) -> Response
```

Perform the media api operation for admin dashboard.

#### `search`

```python
async def search(self, request: Request) -> Response
```

Perform the search operation for admin dashboard.

#### `palette_api`

```python
async def palette_api(self, request: Request) -> Response
```

Return command-palette results (models + readable records) as JSON.

#### `saved_view_save`

```python
async def saved_view_save(self, request: Request, model_name: str) -> Response
```

Persist the current query string as a named, per-user view.

#### `saved_view_apply`

```python
async def saved_view_apply(self, request: Request, model_name: str, name: str) -> Response
```

Redirect to the list URL captured by a saved view.

#### `saved_view_delete`

```python
async def saved_view_delete(self, request: Request, model_name: str, name: str) -> Response
```

Delete one of the current user's saved views.

#### `duplicate_view`

```python
async def duplicate_view(self, request: Request, model_name: str, object_id: str) -> Response
```

Create a copy of a record; the copy gets a fresh primary key.

#### `impersonate_start`

```python
async def impersonate_start(self, request: Request) -> Response
```

Begin impersonating another user for this session.

#### `impersonate_stop`

```python
async def impersonate_stop(self, request: Request) -> Response
```

End impersonation for this session.

#### `relationship_choices`

```python
async def relationship_choices(self, request: Request, model_name: str, field_name: str) -> Response
```

Perform the relationship choices operation for admin dashboard.

#### `model_export`

```python
async def model_export(self, request: Request, model_name: str) -> Response
```

Perform the model export operation for admin dashboard.

#### `model_import`

```python
async def model_import(self, request: Request, model_name: str) -> Response
```

Validate an import, enforce model permissions, and report transaction outcomes.

#### `settings_view`

```python
async def settings_view(self, request: Request) -> Response
```

Render the settings page for the current request.

#### `history`

```python
async def history(self, request: Request, model_name: str, object_id: str) -> Response
```

Perform the history operation for admin dashboard.

#### `activity_view`

```python
async def activity_view(self, request: Request) -> Response
```

Render the activity page for the current request.

#### `activity_export`

```python
async def activity_export(self, request: Request) -> Response
```

Perform the activity export operation for admin dashboard.

#### `notifications_api`

```python
async def notifications_api(self, request: Request) -> Response
```

Return and update durable per-user admin notifications.

#### `notification_preferences`

```python
async def notification_preferences(self, request: Request) -> Response
```

Perform the notification preferences operation for admin dashboard.

#### `audit_verify`

```python
async def audit_verify(self, request: Request) -> Response
```

Perform the audit verify operation for admin dashboard.

#### `webauthn_api`

```python
async def webauthn_api(self, request: Request) -> Response
```

Perform the webauthn api operation for admin dashboard.

#### `trusted_devices_api`

```python
async def trusted_devices_api(self, request: Request, device_id: str | None=None) -> Response
```

Perform the trusted devices api operation for admin dashboard.

#### `mfa_recovery_api`

```python
async def mfa_recovery_api(self, request: Request) -> Response
```

Perform the mfa recovery api operation for admin dashboard.

#### `operations_view`

```python
async def operations_view(self, request: Request) -> Response
```

Render the operations page for the current request.

#### `operations_tasks_api`

```python
async def operations_tasks_api(self, request: Request) -> Response
```

Perform the operations tasks api operation for admin dashboard.

#### `get_urls`

```python
def get_urls(self) -> list[tuple[str, str, Any]]
```

Return the urls.

---

## Admin Configuration

```python
AdminConfig(self, site_title: str='Flaxon Admin', site_header: str='Flaxon Administration', index_title: str='Welcome to Flaxon Admin', enable_dark_mode: bool=True, enable_search: bool=True, enable_actions: bool=True, enable_filters: bool=True, enable_pagination: bool=True, logo_url: str | None=None, custom_styles: str | None=None, custom_scripts: str | None=None, timezone: str='UTC', settings: dict[str, Any] | None=None, action_bulk_limit: int=1000, allow_impersonation: bool=False, import_max_rows: int=5000, import_max_bytes: int=5 * 1024 * 1024, enable_extensions: bool=True, disabled_extensions: tuple[str, ...]=(), extensions: list[Any] | None=None, security_headers: bool=True, content_security_policy: str | None=None)
```

Admin config implementation for the admin subsystem.

[View implementation](https://github.com/aldanedev-create/flaxon/blob/8555c0d3d163239ad921b5655bb8469fc525b644/src/flaxon/admin/config.py#L6)

Public methods and properties

#### `to_dict`

```python
def to_dict(self) -> dict[str, Any]
```

Return a dictionary representation of the current value.

---

## Registry

```python
Registry(self)
```

Registry implementation for the admin subsystem.

[View implementation](https://github.com/aldanedev-create/flaxon/blob/8555c0d3d163239ad921b5655bb8469fc525b644/src/flaxon/admin/registry.py#L115)

Public methods and properties

#### `register`

```python
def register(self, model: Any, **options: Any) -> None
```

Perform the register operation for registry.

A `Resource` subclass is an additive shorthand: it is translated into
the same options the legacy `register(Model, **options)` call accepts.
Every pre-existing registration path is untouched.

#### `unregister`

```python
def unregister(self, model: Any) -> None
```

Perform the unregister operation for registry.

#### `get`

```python
def get(self, name: str) -> AdminModel | None
```

Retrieve the requested value using this object's configured behavior.

#### `get_by_model`

```python
def get_by_model(self, model: Any) -> AdminModel | None
```

Return the by model.

#### `get_all`

```python
def get_all(self) -> list[AdminModel]
```

Return all matching stored entries.

#### `clear`

```python
def clear(self) -> None
```

Remove the stored entries.

---

## Admin Model

```python
AdminModel(self, model: Any, *, list_display: list[str] | None=None, list_filter: list[str] | None=None, search_fields: list[str] | None=None, fields: list[str] | None=None, readonly_fields: list[str] | None=None, ordering: list[str] | None=None, name: str | None=None, icon: str | None=None, actions: dict[str, Any] | list[Any] | tuple[Any, ...] | None=None, can_view: Any | None=None, can_add: Any | None=None, can_change: Any | None=None, can_delete: Any | None=None, validate_import: Any | None=None, queryset: Any | None=None, fieldsets: dict[str, list[str]] | None=None, widgets: dict[str, str] | None=None, inlines: dict[str, Any] | None=None, resource: Any | None=None, fields_for_form: list[str] | None=None, filters: Any=None, lenses: Any=None, policy: Any=None)
```

Admin model implementation for the admin subsystem.

[View implementation](https://github.com/aldanedev-create/flaxon/blob/8555c0d3d163239ad921b5655bb8469fc525b644/src/flaxon/admin/registry.py#L13)

Public methods and properties

#### `get_name`

```python
def get_name(self) -> str
```

Return the name.

#### `get_verbose_name`

```python
def get_verbose_name(self) -> str
```

Return the verbose name.

#### `get_verbose_name_plural`

```python
def get_verbose_name_plural(self) -> str
```

Return the verbose name plural.

#### `add_action`

```python
def add_action(self, name: str, func: Any) -> None
```

Add the action.

#### `get_actions`

```python
def get_actions(self) -> dict[str, Any]
```

Return the actions.

#### `get_permission_hook`

```python
def get_permission_hook(self, action: str) -> Any | None
```

Return the permission hook.

#### `display_value`

```python
def display_value(obj: Any, field: Any) -> Any
```

Resolve a list column like Flask-Admin's `column_formatters`.

---

## Admin Views

## Base View

```python
AdminView(self, admin_model: Any, request: Request, dashboard: Any)
```

Admin view implementation for the admin subsystem.

[View implementation](https://github.com/aldanedev-create/flaxon/blob/8555c0d3d163239ad921b5655bb8469fc525b644/src/flaxon/admin/views.py#L57)

Public methods and properties

#### `invalid_form`

```python
async def invalid_form(self, error: Any, data: Any, template: Any, obj: Any=None) -> Any
```

Perform the invalid form operation for admin view.

#### `render`

```python
async def render(self) -> HTMLResponse | RedirectResponse
```

Render the requested content using the supplied context.

---

## Change List View

```python
class ChangeListView
```

Change list view implementation for the admin subsystem.

[View implementation](https://github.com/aldanedev-create/flaxon/blob/8555c0d3d163239ad921b5655bb8469fc525b644/src/flaxon/admin/views.py#L141)

Public methods and properties

#### `render`

```python
async def render(self) -> HTMLResponse
```

Render the requested content using the supplied context.

---

## Detail View

```python
DetailView(self, admin_model: Any, request: Request, dashboard: Any, object_id: str)
```

Detail view implementation for the admin subsystem.

[View implementation](https://github.com/aldanedev-create/flaxon/blob/8555c0d3d163239ad921b5655bb8469fc525b644/src/flaxon/admin/views.py#L349)

Public methods and properties

#### `render`

```python
async def render(self) -> HTMLResponse
```

Render the requested content using the supplied context.

---

## Create View

```python
class CreateView
```

Create view implementation for the admin subsystem.

[View implementation](https://github.com/aldanedev-create/flaxon/blob/8555c0d3d163239ad921b5655bb8469fc525b644/src/flaxon/admin/views.py#L382)

Public methods and properties

#### `render`

```python
async def render(self) -> HTMLResponse | RedirectResponse
```

Render the requested content using the supplied context.

---

## Update View

```python
UpdateView(self, admin_model: Any, request: Request, dashboard: Any, object_id: str)
```

Update view implementation for the admin subsystem.

[View implementation](https://github.com/aldanedev-create/flaxon/blob/8555c0d3d163239ad921b5655bb8469fc525b644/src/flaxon/admin/views.py#L469)

Public methods and properties

#### `render`

```python
async def render(self) -> HTMLResponse | RedirectResponse
```

Render the requested content using the supplied context.

---

## Delete View

```python
DeleteView(self, admin_model: Any, request: Request, dashboard: Any, object_id: str)
```

Delete view implementation for the admin subsystem.

[View implementation](https://github.com/aldanedev-create/flaxon/blob/8555c0d3d163239ad921b5655bb8469fc525b644/src/flaxon/admin/views.py#L673)

Public methods and properties

#### `render`

```python
async def render(self) -> HTMLResponse | RedirectResponse
```

Render the requested content using the supplied context.

---

## Decorators

## admin\_model

```python
def admin_model(**options: Any) -> Callable[[type], type]
```

Decorator to register a model class with the default admin registry.

[View implementation](https://github.com/aldanedev-create/flaxon/blob/8555c0d3d163239ad921b5655bb8469fc525b644/src/flaxon/admin/decorators.py#L12)

---

## admin\_action

```python
def admin_action(name: str | None=None) -> Callable[[Callable[..., Any]], Callable[..., Any]]
```

Decorator to mark a function or method as an admin bulk action.

[View implementation](https://github.com/aldanedev-create/flaxon/blob/8555c0d3d163239ad921b5655bb8469fc525b644/src/flaxon/admin/decorators.py#L22)

---

## admin\_display

```python
def admin_display(header: str | None=None) -> Callable[[Callable[..., Any]], Callable[..., Any]]
```

Decorator to mark a method as a custom column display in admin views.

[View implementation](https://github.com/aldanedev-create/flaxon/blob/8555c0d3d163239ad921b5655bb8469fc525b644/src/flaxon/admin/decorators.py#L36)

---

## Exceptions

## AdminError

```python
class AdminError
```

Report a admin failure.

[View implementation](https://github.com/aldanedev-create/flaxon/blob/8555c0d3d163239ad921b5655bb8469fc525b644/src/flaxon/admin/exceptions.py#L6)

---

## ModelNotFoundError

```python
class ModelNotFoundError
```

Report a model not found failure.

[View implementation](https://github.com/aldanedev-create/flaxon/blob/8555c0d3d163239ad921b5655bb8469fc525b644/src/flaxon/admin/exceptions.py#L12)

---

## PermissionDeniedError

```python
class PermissionDeniedError
```

Report a permission denied failure.

[View implementation](https://github.com/aldanedev-create/flaxon/blob/8555c0d3d163239ad921b5655bb8469fc525b644/src/flaxon/admin/exceptions.py#L18)

---

## ValidationError

```python
class ValidationError
```

Report a validation failure.

[View implementation](https://github.com/aldanedev-create/flaxon/blob/8555c0d3d163239ad921b5655bb8469fc525b644/src/flaxon/admin/exceptions.py#L24)

## Production Services

These services are available for durable Admin integrations:

```
from flaxon.admin import (
    DurableJobStore, DurableJobWorker, ImmutableAuditLog,
    NotificationService, ResumableUploadStore, WebAuthnService,
)
```

| Service | Purpose |
| --- | --- |
| `DurableJobStore` | Persist queued, running, completed, and failed jobs with retry metadata. |
| `DurableJobWorker` | Register named handlers and process due jobs. |
| `ImmutableAuditLog` | Append hash-chained records and verify tamper evidence. |
| `NotificationService` | Store preferences and per-user channel delivery records. |
| `ResumableUploadStore` | Persist upload sessions, chunks, and final SHA-256 validation. |
| `WebAuthnService` | Delegate registration and assertion ceremonies to an injected provider. |

## HTTP Endpoints

| Method | Path | Description |
| --- | --- | --- |
| `POST` | `/admin/media/resumable` | Create a resumable upload session. |
| `GET` | `/admin/media/resumable/{upload_id}` | Read the current upload offset and expiry. |
| `PATCH` | `/admin/media/resumable/{upload_id}` | Upload a raw byte chunk using `Upload-Offset`. |
| `POST` | `/admin/media/resumable/{upload_id}/complete` | Validate and persist the completed upload. |
| `GET` | `/admin/media/folders` | List configured media folders. |
| `POST` | `/admin/media/folders` | Create a media folder with a CSRF header. |
| `DELETE` | `/admin/media/folders/{folder}` | Delete a folder and its stored files. |
| `POST` | `/admin/media/bulk` | Delete selected media names with a CSRF header. |
| `PATCH` | `/admin/media/{filename}` | Rename an asset or update allowed metadata. |
| `DELETE` | `/admin/media/{filename}` | Delete one asset with a CSRF header. |
| `GET` | `/admin/media/{filename}/signed-url` | Return a storage signed URL when the adapter supports it. |
| `GET` | `/admin/notifications/preferences` | Read the current user’s notification preferences. |
| `POST` | `/admin/notifications/preferences` | Update preferences with a CSRF header. |
| `GET` | `/admin/audit/verify` | Verify the persisted audit hash chain. |
| `POST` | `/admin/profile/webauthn/register/begin` | Start provider-backed credential registration. |
| `POST` | `/admin/profile/webauthn/register/finish` | Complete credential registration. |
| `POST` | `/admin/profile/webauthn/authenticate/begin` | Start provider-backed authentication. |
| `POST` | `/admin/profile/webauthn/authenticate/finish` | Verify an authentication assertion. |
| `GET` | `/admin/profile/trusted-devices` | List the signed-in user's trusted devices. |
| `POST` | `/admin/profile/trusted-devices` | Issue one opaque trusted-device token after MFA. |
| `DELETE` | `/admin/profile/trusted-devices/{device_id}` | Revoke one trusted device. |
| `POST` | `/admin/profile/mfa/recovery-codes` | Rotate MFA recovery codes and revoke trusted devices. |
| `GET` | `/admin/cms/api/scheduler/jobs` | Inspect durable scheduled-publication jobs. |
| `POST` | `/admin/cms/api/scheduler/jobs/{job_id}/retry` | Requeue a failed scheduled-publication job. |
| `GET` | `/admin/cms/api/media` | List reusable Admin media for CMS fields. |

All authenticated Admin mutations require the session cookie and
`X-CSRF-Token`. Use `redis_url` for shared sessions, rate limits, and
multi-worker coordination.

## Authorization

```
from flaxon.admin import (
    AsyncAuthorizationProvider,
    CasbinAuthorizationProvider,
    DefaultAuthorizationProvider,
    PermissionCatalog,
    RedisPolicySynchronizer,
    default_group_definitions,
)
```

`PermissionCatalog` exposes readable definitions for model `view`, `add`,
`change`, and `delete` actions plus CMS capabilities. `DefaultAuthorizationProvider`
is dependency-free and supports legacy aliases during migration. Set
`strict_permissions=True` on `AdminDashboard` to require exact capabilities.
`CasbinAuthorizationProvider` is an optional adapter for an application-owned
PyCasbin enforcer; Casbin is not a Flaxon runtime dependency.

Use `default_group_definitions()` to seed the named `Administrator`, `Content
Editor`, `Publisher`, `Media Manager`, `Warehouse Staff`, `Support Agent`, and
`Read Only` groups. The legacy `staff` and `editor` names remain available for
migrations. A provider may implement async `has_permission`; Admin awaits it
at every protected request boundary. `RedisPolicySynchronizer` publishes
policy-change events and calls the enforcer's `load_policy()` in every worker.

## Optional production dependencies

Install the feature groups explicitly:

```
pip install "flaxon[admin,policy,scheduler]"
```

The `admin` group adds `nh3`, Pillow, `python-magic`, Argon2, and WebAuthn;
`policy` adds PyCasbin; `scheduler` adds APScheduler. `python-magic` also
requires the platform's libmagic runtime. `bandit` and `pip-audit` are part of
the development tools for CI security checks.

## Microservice control plane

The control plane is enabled by default when `AdminDashboard` is created. The
JSON API is rooted at `/admin/api/control-plane/` and the browser pages use
the same persistent records.

```
from flaxon.admin import (
    AdminControlPlane,
    RemoteModelAdapter,
    RemoteServiceClient,
    ServiceRegistry,
)
```

```python
ServiceRegistry(self, store: Any | None=None, namespace: str='control_plane')
```

Atomic persistent catalog for services, instances and dependencies.

[View implementation](https://github.com/aldanedev-create/flaxon/blob/8555c0d3d163239ad921b5655bb8469fc525b644/src/flaxon/admin/microservices.py#L61)

Public methods and properties

#### `register`

```python
def register(self, service: dict[str, Any] | ServiceRecord) -> dict[str, Any]
```

Perform the register operation for service registry.

#### `unregister`

```python
def unregister(self, name: str) -> bool
```

Perform the unregister operation for service registry.

#### `get`

```python
def get(self, name: str) -> dict[str, Any] | None
```

Retrieve the requested value using this object's configured behavior.

#### `list`

```python
def list(self) -> builtins.list[dict[str, Any]]
```

Return the matching entries.

#### `set_instance`

```python
def set_instance(self, service: str, instance: dict[str, Any]) -> dict[str, Any]
```

Set the instance.

#### `instances`

```python
def instances(self, service: str | None=None) -> builtins.list[dict[str, Any]]
```

Perform the instances operation for service registry.

#### `set_dependencies`

```python
def set_dependencies(self, service: str, dependencies: builtins.list[str]) -> builtins.list[dict[str, str]]
```

Set the dependencies.

#### `dependencies`

```python
def dependencies(self, service: str | None=None) -> builtins.list[dict[str, str]]
```

Perform the dependencies operation for service registry.

```python
RemoteServiceClient(self, base_url: str, *, token: str | None=None, timeout: float=5.0, retries: int=2)
```

Dependency-free JSON client for service-owned APIs.

It uses standard-library HTTP so the Admin does not require a second web
framework or client package. Applications can subclass it for mTLS or
replace it with their preferred async HTTP transport.

[View implementation](https://github.com/aldanedev-create/flaxon/blob/8555c0d3d163239ad921b5655bb8469fc525b644/src/flaxon/admin/microservices.py#L294)

Public methods and properties

#### `request`

```python
async def request(self, method: str, path: str='/', *, body: Any=None, headers: dict[str, str] | None=None) -> Any
```

Perform the request operation for remote service client.

#### `get`

```python
async def get(self, path: str='/') -> Any
```

Retrieve the requested value using this object's configured behavior.

#### `post`

```python
async def post(self, path: str, body: Any=None) -> Any
```

Register or issue an HTTP POST operation.

#### `patch`

```python
async def patch(self, path: str, body: Any=None) -> Any
```

Register or issue an HTTP PATCH operation.

#### `delete`

```python
async def delete(self, path: str) -> Any
```

Delete the specified entry from the configured store.

```python
RemoteModelAdapter(self, client: RemoteServiceClient, resource: str)
```

Model-shaped adapter for Admin registry entries backed by a service.

[View implementation](https://github.com/aldanedev-create/flaxon/blob/8555c0d3d163239ad921b5655bb8469fc525b644/src/flaxon/admin/microservices.py#L373)

Public methods and properties

#### `get_instances`

```python
async def get_instances(self) -> list[dict[str, Any]]
```

Return the instances.

#### `get_instance`

```python
async def get_instance(self, object_id: str) -> dict[str, Any] | None
```

Return the instance.

#### `create_instance`

```python
async def create_instance(self, data: dict[str, Any]) -> Any
```

Create the instance.

#### `update_instance`

```python
async def update_instance(self, object_id: str, data: dict[str, Any]) -> Any
```

Update the instance.

#### `delete_instance`

```python
async def delete_instance(self, object_id: str) -> Any
```

Delete the instance.

```python
AdminControlPlane(self, dashboard: Any)
```

Admin pages and APIs for service-owned microservice deployments.

[View implementation](https://github.com/aldanedev-create/flaxon/blob/8555c0d3d163239ad921b5655bb8469fc525b644/src/flaxon/admin/microservices.py#L404)

Public methods and properties

#### `page`

```python
async def page(self, request: Request, section: str) -> Response
```

Perform the page operation for admin control plane.

#### `new_service_page`

```python
async def new_service_page(self, request: Request) -> Response
```

Render the new service page for the current request.

#### `service_page`

```python
async def service_page(self, request: Request, service_name: str) -> Response
```

Render the service page for the current request.

#### `access_page`

```python
async def access_page(self, request: Request, username: str) -> Response
```

Render the access page for the current request.

#### `api`

```python
async def api(self, request: Request, resource: str) -> Response
```

Handle a request to this subsystem's API.

## Use this capability in a full-stack app

Flaxon serves Python APIs and Teloce interfaces in one project. Keep validation,
authorization and privileged operations on the server; components call those
endpoints and present their results. Follow the [full-stack lessons](../fullstack/index.html)
and [Teloce integration reference](teloce.html) to connect this capability
to pages, components and application modules.
