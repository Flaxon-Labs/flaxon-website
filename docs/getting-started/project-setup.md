# Getting started with Flaxon

Build a complete application with Python APIs, Teloce HTML components, TypeScript, scoped styles, and a protected admin in one project.

## Starter workflow

The project layout changes from [Flaxon PR #34](https://github.com/aldanedev-create/flaxon/pull/34) are included in the published package. Both the full-stack and basic starters generate `requirements.txt` instead of `pyproject.toml`.

After creating the project, use its interpreter directly; activation is optional:

```
cd my-project
.venv/bin/python -m pip install -r requirements.txt
.venv/bin/python management.py check
.venv/bin/python management.py runserver
```

On Windows PowerShell:

```
Set-Location -LiteralPath my-project
.\.venv\Scripts\python.exe -m pip install -r requirements.txt
.\.venv\Scripts\python.exe management.py check
.\.venv\Scripts\python.exe management.py runserver
```

Run the migrations and administrator setup from the main walkthrough before using the database or Admin. The basic template uses `python -m flaxon run app:app --reload` instead of `management.py`.

### Slow or interrupted creation

Files appear before setup finishes. Wait for the completion message: Python still needs to create `.venv` and install its bundled pip. The updated CLI shows these as separate phases, with elapsed progress and a 120-second timeout per phase. Application dependencies download only when you run `pip install -r requirements.txt`. Disk speed and antivirus scanning may affect environment setup; the CLI cannot guarantee an instant finish.

If setup times out or you cancel it, keep your project files and retry from the parent directory:

```
python -m flaxon new my-project --resume-venv --venv-timeout 300
```

Recovery preserves edited sources, also supports older projects containing `pyproject.toml`, and prints the appropriate install command. Ctrl+C stops the setup process tree. For a new project using an environment you manage yourself:

```
flaxon new my-project --no-venv
```

The updated starter disables automatic background type checking; run `python management.py typecheck` explicitly when needed.

## Create your first application with published 0.4.0

Use Python 3.11 or newer. Install Flaxon in a virtual environment, then generate the starter:

```
python -m venv .venv
# Linux/macOS:
source .venv/bin/activate
# Windows PowerShell: .venv\Scripts\Activate.ps1
python -m pip install "flaxon[standard]"
flaxon new my-project
cd my-project
python -m pip install -e .
python management.py check
python management.py makemigrations
python management.py migrate
python management.py setup-admin
python management.py runserver
```

Open **http://127.0.0.1:8000/**. The welcome page's **Try your Python API** button calls `/api/welcome/status` through a TypeScript helper. Open `/admin/login` to sign in with the account you created.

There is no preset administrator or password. `setup-admin` (also `createsuperuser`) accepts your chosen nonempty password, up to 128 characters. With `DEBUG=True`, no strength warning is shown. With `DEBUG=False`, a weak password produces a recommendation for a long, unique production password but is still accepted. Confirmation must match. Other Admin account creation, password changes, and resets retain their existing validation policy. Password entry is hidden; passwords are hashed before storage. Create accounts before starting the server, or restart it after adding an account from the command line.

`flaxon new my-project --template basic` keeps the smaller Python API starter available. The default `fullstack` template includes the interface, module, database, and admin.

## Choose your interface

Flaxon supports complete websites with **Jinax** (server-rendered HTML templates) and interactive applications with **Teloce** (compiled HTML components and TypeScript). The starter demonstrates both: `/` uses Teloce and `/server-page` uses Jinax. You can choose either for your whole application or combine them.

For a Jinax-only application, keep `app.use_templates(...)`, remove `app.use_teloce(...)`, and change the root route to return `app.jinax.render_response("welcome.html", {"project_name": PROJECT_NAME})`. Your Python modules, API routes, database, and admin remain available.

## Understand the generated project

| File or directory | Purpose |
| --- | --- |
| `app.py` | Compose the application, mount the module, configure Teloce, and serve `/`. |
| `templates/welcome.html` | Complete Jinax HTML page at `/server-page`. |
| `flaxon_cli.py` | Register custom commands owned by your feature modules. |
| `settings.py` | Shared database URL, security, paths, and enabled features. |
| `modules/welcome/module.py` | Your first module-owned Python API. |
| `modules/welcome/ui/Welcome.html` | Welcome component with `lang="ts"` and scoped CSS. |
| `modules/welcome/ui/api.ts` | Typed browser helper for the module API. |
| `ui/app.html` | Root component importing the welcome interface. |
| `public/` | Global CSS and favicon served at `/assets`. |
| `management.py` | Project-local migrations and administrator creation. |
| `models.py` / `admin.py` | ORM schema and explicit Admin registration. |
| `migrations/` | Generated Python migrations from model changes. |
| `data/` | Local database and uploads; excluded from Git. |

Teloce compiles the browser code; Flaxon handles requests, Python modules, persistence, and administration. The welcome example does not need a separate Node development server.

## Run and extend module-owned commands

From the generated project directory, run:

```
flaxon welcome
flaxon welcome-status
```

These commands live in `modules/welcome/module.py`, using `@welcome.cli_command(...)`. The first is synchronous; the second awaits the module's async status helper. `flaxon_cli.py` exposes them with `welcome.install_cli_commands(globals())`. They work without starting the web server or connecting to a database. Add commands to another feature module and install them in `flaxon_cli.py`; use unique names that do not conflict with built-in commands. See the [module guide](../guides/modules.html) and [CLI guide](../lessons/cli.html).

The welcome page links to the [documentation website](https://flaxon-website.vercel.app/docs.html) and uses its hosted logo. The logo and external documentation require internet access; local routes and commands work offline.

## Change the application

1. Edit `modules/welcome/module.py` to add a Python endpoint.
2. Update `api.ts` to call that endpoint and describe its response with a TypeScript interface.
3. Update `Welcome.html` to show the result. Its scoped styles belong to the component.
4. Add a module for each feature and mount it in `app.py`. Keep its UI beside its Python routes.
5. Edit models, run `python management.py makemigrations`, review the generated Python migration, then run `python management.py migrate`.

Check migration status with `python management.py migrate --status`. `python management.py createsuperuser` is an alias for `setup-admin`; existing usernames are never overwritten. Run `python management.py --help` for command help.

## Learn the rest of Flaxon

Follow the [ten full-stack lessons](../fullstack/index.html) in order, from your first application through TypeScript, navigation, modules, persistence, live updates, and deployment.

| Next step | Documentation |
| --- | --- |
| Installation and alternatives | [Installation](installation.html), [quick start](quickstart.html) |
| Server foundations | [Routing](../core-concepts/routing.html), [requests](../core-concepts/requests.html), [responses](../core-concepts/responses.html), [validation](../core-concepts/validation.html) |
| UI and browser code | [Teloce SPA guide](../guides/teloce-spa.html), [Teloce API](../api/teloce.html), [components lesson](../fullstack/02-components.html), [TypeScript lesson](../fullstack/04-typescript.html) |
| Application structure | [Modules](../guides/modules.html), [module lesson](../fullstack/07-modules.html), [configuration](../configuration.html) |
| Data and users | [Databases](../guides/databases.html), [authentication](../guides/authentication.html), [authorization](../guides/authorization.html) |
| Admin and content | [Admin guide](../admin-guide.html), [admin/CMS](../guides/admin-cms.html), [production admin](../guides/admin-production.html) |
| Other server capabilities | [Tasks](../guides/tasks.html), [WebSockets](../guides/websockets.html), [mail](../guides/mail.html), [GraphQL](../graphql.html), [plugins](../guides/plugins.html) |
| Ship and maintain | [Testing](../guides/testing.html), [security](../security.html), [deployment](../deployment.html), [maintenance](../maintenance.html) |
| Complete reference and examples | [All documentation](index.html#complete-documentation-directory) |

Before deployment, set `FLAXON_DEBUG=0`, use HTTPS, review permissions, back up `data/`, and follow the deployment and production-admin guides. The starter uses local SQLite and local uploads for a single application instance. Deploy the project sources or an editable installation; packaging your own application as a wheel requires including its UI and public files.

See [ORM and settings](../guides/orm.html) for the complete management workflow and legacy migration transition.

## Getting started

The canonical guide is now [Getting started with Flaxon](project-setup.html).

It covers `flaxon new`, the modular Teloce welcome app, migrations, administrator setup, and links to the rest of the learning material. Browse the [complete documentation directory](index.html) or follow the [ten full-stack lessons](../fullstack/index.html).
