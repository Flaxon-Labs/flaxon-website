# Flaxon documentation

Flaxon brings Python APIs, Teloce interfaces, TypeScript, modules, persistence, and administration into one full-stack application. Teloce compiles your HTML components and browser scripts; Flaxon serves the application and runs its Python features.

## Start here

```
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

The default starter welcomes you at `/`, demonstrates a module-owned Python API from TypeScript, and includes a protected `/admin`. Try `/server-page` for the complete Jinax example, and run `flaxon welcome` or `flaxon welcome-status` for module-owned custom commands. Choose Flaxon + Jinax for server-rendered applications, Flaxon + Teloce for interactive interfaces, or combine them. There is no default administrator password. Read [getting started](project-setup.html) for virtual environments, project files, command details, and deployment boundaries.

## A complete learning path

1. **Build the server:** [routing](../core-concepts/routing.html), [requests](../core-concepts/requests.html), [validation](../core-concepts/validation.html), [databases](../guides/databases.html), and [authentication](../guides/authentication.html).
2. **Build the interface:** [Teloce SPA](../guides/teloce-spa.html), [HTML components](../fullstack/02-components.html), [typed APIs](../fullstack/03-typed-api.html), and [TypeScript](../fullstack/04-typescript.html).
3. **Organize features:** [modules](../guides/modules.html), [navigation](../fullstack/06-routing.html), and [admin/CMS](../guides/admin-cms.html).
4. **Ship responsibly:** [testing](../guides/testing.html), [security](../security.html), [production](../fullstack/10-production.html), and [deployment](../deployment.html).

## Build a complete project manager

Follow the [copy-and-paste ebook course](../fullstack/project-manager/index.html).
Start with `flaxon new project_manager`, then build working authentication,
owned projects, tasks, a Teloce HTML SPA with scoped CSS and signals, staff Admin,
CMS help content, tests and Render deployment. Every chapter names the files to
create or replace and includes the complete code and verification commands.

## Ten full-stack concept lessons

Work through [the course overview](../fullstack/index.html), then follow these lessons:

* [Lesson 1: Understand the page lifecycle](../fullstack/01-first-app.html)
* [Lesson 2: Build useful components and scoped styles](../fullstack/02-components.html)
* [Lesson 3: Connect writes to validated Python endpoints](../fullstack/03-typed-api.html)
* [Lesson 4: Use TypeScript without sending types to browsers](../fullstack/04-typescript.html)
* [Lesson 5: Configure the document head and CDN resources](../fullstack/05-head-and-cdn.html)
* [Lesson 6: Add pages and direct-link navigation](../fullstack/06-routing.html)
* [Lesson 7: Organize full-stack features with modules](../fullstack/07-modules.html)
* [Lesson 8: Persist data and authorize every operation](../fullstack/08-data-and-security.html)
* [Lesson 9: Add live updates and test the full boundary](../fullstack/09-live-updates.html)
* [Lesson 10: Build, deploy and maintain the complete application](../fullstack/10-production.html)

## Complete documentation directory

Use the guides for explanations, the API pages for reference, and the examples for working patterns. The directory below lists every Markdown document in this documentation tree, including older lessons and editor guides.

### Foundations and operations

* [Flaxon Admin Dashboard Guide](../admin-guide.html)
* [Architecture](../architecture.html)
* [Flaxon & Plugins - Quick Reference Cheat Sheet](../cheatsheet.html)
* [Flaxon CMS](../cms.html)
* [Data Studio (tortoise-orm-studio)](../studio.html)
* [Configuration](../configuration.html)
* [Contributing to Flaxon](../contributing.html)
* [Deployment](../deployment.html)
* [Flaxon ecosystem](../guides/ecosystem.html)
* [Getting started](../getting-starting.html)
* [Getting started with Flaxon](project-setup.html)
* [GraphQL API Example](../graphql.html)
* [Installation](installation.html)
* [Email](../guides/mail.html)
* [Maintenance Guide](../maintenance.html)
* [Migration Guide](../migration-guide.html)
* [Performance](../performance.html)
* [Philosophy](../philosophy.html)
* [Full-stack quick start](quickstart.html)
* [Security](../security.html)
* [Flaxon Technical Passport](../tech-passport.html)
* [Flaxon Update Policy](../updates.html)

### Feature guides

* [Admin and CMS Production Guide](../guides/admin-cms.html)
* [Declarative admin resources](../guides/admin-resources.html)
* [Metrics and dashboard cards](../guides/admin-metrics.html)
* [Admin actions](../guides/admin-actions.html)
* [Filters, lenses and safety](../guides/admin-filters-and-safety.html)
* [Admin extensions with Teloce](../guides/admin-extensions.html)
* [Flaxon Admin in Production](../guides/admin-production.html)
* [Authentication](../guides/authentication.html)
* [Request performance and authentication migration](../guides/request-security-upgrade.html)
* [Authorization](../guides/authorization.html)
* [Databases](../guides/databases.html)
* [Debugging](../guides/debugging.html)
* [FastMCP Integration](../guides/fastmcp.html)
* [GraphQL API Example](../guides/graphql.html)
* [Jinax Templates](../guides/jinax.html)
* [Admin and CMS with microservices](../guides/microservices.html)
* [Middleware](../core-concepts/middleware.html)
* [Mobile Development](../guides/mobile-backends.html)
* [Modules Guide](../guides/modules.html)
* [OpenAPI, Swagger UI, and ReDoc](../guides/openapi.html)
* [Project templates](../guides/project-templates.html)
* [Plugins](../guides/plugins.html)
* [Optional Teloce plugins: PWA, forms, i18n, accessibility and head](../guides/teloce-first-party-plugins.html)
* [Pydantic Integration](../guides/pydantic.html)
* [Requests](../core-concepts/requests.html)
* [Responses](../core-concepts/responses.html)
* [Routing](../core-concepts/routing.html)
* [Growing a Flaxon application](../guides/scaling.html)
* [Tasks](../guides/tasks.html)
* [Teloce Spa](../guides/teloce-spa.html)
* [Teloce SSR and browser debugging](../guides/teloce-ssr-debugging.html)
* [Testing](../guides/testing.html)
* [Validation](../core-concepts/validation.html)
* [WebSockets](../guides/websockets.html)

### API reference

* [Admin and CMS API Reference](../api/admin-cms.html)
* [Admin API Reference](../api/admin.html)
* [Admin extension API](../api/admin-extensions.html)
* [Application API](../api/application.html)
* [GraphQL API Reference](../api/graphql.html)
* [HTTP API](../api/http.html)
* [Jinax API](../api/jinax.html)
* [Routing API](../api/routing.html)
* [Security API](../api/security.html)
* [Tasks API](../api/tasks.html)
* [Teloce full-stack integration: API reference](../api/teloce.html)
* [Testing API](../api/testing.html)
* [Validation API](../api/validation.html)
* [WebSocket API](../api/websocket.html)

### Full-stack course

* [Lesson 1: Understand the page lifecycle](../fullstack/01-first-app.html)
* [Lesson 2: Build useful components and scoped styles](../fullstack/02-components.html)
* [Lesson 3: Connect writes to validated Python endpoints](../fullstack/03-typed-api.html)
* [Lesson 4: Use TypeScript without sending types to browsers](../fullstack/04-typescript.html)
* [Lesson 5: Configure the document head and CDN resources](../fullstack/05-head-and-cdn.html)
* [Lesson 6: Add pages and direct-link navigation](../fullstack/06-routing.html)
* [Lesson 7: Organize full-stack features with modules](../fullstack/07-modules.html)
* [Lesson 8: Persist data and authorize every operation](../fullstack/08-data-and-security.html)
* [Lesson 9: Add live updates and test the full boundary](../fullstack/09-live-updates.html)
* [Lesson 10: Build, deploy and maintain the complete application](../fullstack/10-production.html)
* [Learn full-stack Flaxon in ten lessons](../fullstack/index.html)

### Worked examples

* [Android Backend Example](../examples/android-backend.html)
* [Basic API Example](../examples/basic-api.html)
* [CMS Example](../examples/cms/admin-cms/example-cms.html)
* [Full Admin and CMS Example](../examples/cms/full-admin-cms/index.html)
* [FastMCP Example](../examples/fastmcp-app.html)
* [Frontend Integration Examples](../examples/frontend-integration.html)
* [GraphQL Example](../examples/grahql/index.html)
* [Jinax Website Example](../examples/jinax-website.html)
* [Large Application Example](../examples/large-application.html)
* [Mail Example](../examples/mail/index.html)
* [Modules Example: Catalog and Orders](../examples/modules/index.html)
* [OpenAPI API Example](../examples/openapi.html)
* [Pydantic API Example](../examples/pydantic-api.html)
* [React frontend and API](../examples/react-backend.html)
* [Flaxon + React example](../examples/react-backend/index.html)
* [School portal: Admin plus Flaxon modules](../examples/school-portal.html)
* [WebSocket Chat Example](../examples/websocket-chat.html)
* [Flaxon WhatsApp-style Chat](../examples/whatsapp-chat/index.html)

### Additional lessons and cheat sheets

* [Admin and CMS Cheat Sheet](../lessons/admin-cheatsheet.html)
* [Building Flaxon Plugins](../lessons/building-flaxon-plugins.html)
* [CLI Reference](../lessons/cli.html)
* [Flaxon Features](../lessons/features.html)
* [Flaxon Cheat Sheet](../lessons/flaxon-cheat-sheet.html)
* [Industrial Admin Customization](../lessons/industrial-admin-customization.html)
* [Deploying Flaxon Apps](../lessons/platform-deployment.html)
* [Building a Production App with Modules](../lessons/production-app-guide.html)
* [Teloce Integration Reference](../api/teloce.html)
* [Flaxon VS Code Extension Cheat Sheet](../lessons/vscode-cheatsheet.html)

### AI-facing docs (generated)

* [Tutorial ladder](../tutorial-ladder.html)
* [Cookbook](../cookbook.html)
* [Verified pitfalls](../ai/pitfalls.html)
* [AI API reference](../ai/api-reference.html)
* [Recipe: minimal API](../ai/recipes/api.html)
* [Recipe: database](../ai/recipes/database.html)
* [Recipe: admin resource](../ai/recipes/admin-resource.html)
* [Recipe: metric](../ai/recipes/metric.html)
* [Recipe: action](../ai/recipes/action.html)
* [Recipe: Teloce field](../ai/recipes/teloce-field.html)
* [Recipe: WebSocket room](../ai/recipes/websocket-room.html)

### Internal

* [Production Readiness Audit](https://github.com/aldanedev-create/flaxon/blob/8555c0d3d163239ad921b5655bb8469fc525b644/docs/internal/production-audit.md)

### VS Code extension

* [Flaxon VS Code Extension - Advanced Guide](../editor/advanced.html)
* [Flaxon VS Code Extension - Features Guide](../editor/features.html)
* [Flaxon VS Code Extension - Getting Started](../editor/getting-started.html)
* [Flaxon VS Code Extension - Quick Cheat Sheet](../editor/quick-cheat-sheet.html)
* [ORM, settings, and management commands](../guides/orm.html)
* [ORM Admin custom pages](../guides/orm-admin-custom-pages.html)
* [01 | Preview and CLI setup](../fullstack/project-manager/01.html)
* [02 | Settings, management and application composition](../fullstack/project-manager/02.html)
* [03 | Models and Python migrations](../fullstack/project-manager/03.html)
* [04 | Customer authentication and sessions](../fullstack/project-manager/04.html)
* [05 | Owned project APIs](../fullstack/project-manager/05.html)
* [06 | Task workflow](../fullstack/project-manager/06.html)
* [07 | Backend tests](../fullstack/project-manager/07.html)
* [08 | Teloce HTML shell and scoped CSS](../fullstack/project-manager/08.html)
* [09 | Login and project screens](../fullstack/project-manager/09.html)
* [10 | Task components, signals and progress](../fullstack/project-manager/10.html)
* [11 | SPA routing and direct refresh](../fullstack/project-manager/11.html)
* [12 | Staff Admin](../fullstack/project-manager/12.html)
* [13 | CMS help and sample data](../fullstack/project-manager/13.html)
* [14 | Full-stack verification](../fullstack/project-manager/14.html)
* [15 | Production build and Render](../fullstack/project-manager/15.html)
* [JSON serialization and migration](../guides/json-serialization.html)
* [Release readiness audit](../releases/readiness-audit.html)
* [Routing and quality audit](../quality-audit.html)
* [16 | PWA: installation, offline fallback and updates](../fullstack/project-manager/16.html)
* [Type-check Teloce interfaces](../guides/typecheck.html)
* [Publishing releases](../publishing.html)

## Tutorial: Discord clone and bot platform

* [Discord clone tutorial overview](../tutorials/discord-clone/index.html)
* [Lesson 1 — Overview: the system you are about to build](../tutorials/discord-clone/01-overview.html)
* [Lesson 2 — Scaffold the app with `flaxon new`](../tutorials/discord-clone/02-scaffold.html)
* [Lesson 3 — The data model and migrations](../tutorials/discord-clone/03-data-model.html)
* [Lesson 4 — App context and dependency injection](../tutorials/discord-clone/04-context-and-di.html)
* [Lesson 5 — Authentication](../tutorials/discord-clone/05-authentication.html)
* [Lesson 6 — Servers, channels, and permissions](../tutorials/discord-clone/06-servers-channels.html)
* [Lesson 7 — Messages: durable history and cursor pagination](../tutorials/discord-clone/07-messages.html)
* [Lesson 8 — Bot tokens and slash commands](../tutorials/discord-clone/08-bot-tokens-commands.html)
* [Lesson 9 — Bot events: subscriptions, idempotency, retries](../tutorials/discord-clone/09-bot-events.html)
* [Lesson 10 — Realtime: ChannelHub and the WebSocket module](../tutorials/discord-clone/10-realtime-hub.html)
* [Lesson 11 — Multi-worker: making realtime survive more than one process](../tutorials/discord-clone/11-multi-worker.html)
* [Lesson 12 — Flaxon Admin: moderation without custom CRUD](../tutorials/discord-clone/12-admin.html)
* [Lesson 13 — CMS: an editorial layer beside the app data](../tutorials/discord-clone/13-cms.html)
* [Lesson 14 — The SPA: types, API client, and app shell](../tutorials/discord-clone/14-spa.html)
* [Lesson 15 — Wiring the UI: components and the WebSocket layer](../tutorials/discord-clone/15-wiring-ui.html)
* [Lesson 16 — Security review: audit what you actually built](../tutorials/discord-clone/16-security.html)
* [Lesson 17 — Seed it and run it](../tutorials/discord-clone/17-seed-and-run.html)
* [Lesson 18 — Testing the whole system](../tutorials/discord-clone/18-testing.html)
* [Lesson 19 — Deployment and hardening](../tutorials/discord-clone/19-deployment.html)
