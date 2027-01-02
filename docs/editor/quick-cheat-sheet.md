# Flaxon VS Code Extension - Quick Cheat Sheet

> A 2-minute overview of everything the Flaxon VS Code Extension provides.

---

## 🚀 Main Features

✅ Route Explorer

View every route in your project from the sidebar.

---

✅ CodeLens

Run or debug routes directly above your functions.

```
@app.get("/users")
# ▶ Run    🐛 Debug
async def get_users():
    ...
```

---

✅ IntelliSense

Smart auto-completion for:

* Routes
* Schemas
* Validation
* Exceptions
* Requests
* WebSockets

---

✅ Snippets

| Trigger | Creates |
| --- | --- |
| `froute` | GET Route |
| `fpost` | POST Route |
| `fws` | WebSocket |
| `fschema` | Schema |
| `fplugin` | Plugin |
| `ftest` | Test |

---

✅ Hover Documentation

Hover over Flaxon APIs to see documentation without leaving the editor.

---

✅ Diagnostics

Detects:

* Missing imports
* Invalid routes
* Non-async handlers
* Missing returns
* Schema issues
* WebSocket mistakes

---

✅ One-Click Run

Run your app directly from VS Code.

```
Flaxon: Run App
```

---

✅ Integrated Debugging

Supports:

* Breakpoints
* Variables
* Call Stack
* Exceptions

---

✅ Project Generator

Generate:

* Projects
* Routes
* Schemas
* Plugins

---

## ⌨️ Useful Commands

| Command | Purpose |
| --- | --- |
| Create Project | Generate a new Flaxon project |
| Run App | Start the application |
| Debug App | Launch debugger |
| Show Routes | Open Route Explorer |
| Generate Route | Create route |
| Generate Schema | Create schema |
| Generate Plugin | Create plugin |
| Restart Language Server | Restart IntelliSense |

---

## ⌨️ Shortcuts

| Shortcut | Action |
| --- | --- |
| `Ctrl+Shift+P` | Command Palette |
| `Ctrl+Shift+R` | Route Explorer |
| `Ctrl+Shift+F5` | Run App |
| `Ctrl+Shift+U` | Output Panel |

---

## 📂 Project Detection

The extension automatically activates when it finds:

```
app.py
main.py
run.py
flaxon.py
```

---

## ⚙️ Recommended Settings

```
{
    "flaxon.entryPoint": "app:app",
    "flaxon.enableRouteExplorer": true,
    "flaxon.enableCodeLens": true,
    "flaxon.enableDiagnostics": true,
    "flaxon.enableCompletions": true
}
```

---

## 💡 Typical Workflow

```
Create Project
      ↓
Write Routes
      ↓
Use Snippets
      ↓
Route Explorer
      ↓
Run App
      ↓
Debug
      ↓
Test
```

---

## 🛠 Common Fixes

| Problem | Solution |
| --- | --- |
| No routes | Save the file |
| No IntelliSense | Restart Language Server |
| No CodeLens | Enable CodeLens |
| Extension inactive | Open a Python file |
| Debug issues | Install Python extension |

---

## 📦 Best Experience

Recommended VS Code extensions:

* Python
* Pylance
* Error Lens
* GitHub Pull Requests

---

## 🎯 What You Get

* ⚡ Fast project scaffolding
* 🧠 Intelligent auto-completion
* 📍 Route Explorer
* ▶ One-click run
* 🐛 Integrated debugging
* 🔎 Hover documentation
* 📝 Code snippets
* 📊 Live diagnostics
* 🔌 Language Server support

---

**In short:** The Flaxon VS Code Extension brings an IDE-like development experience to Flaxon, making it easier to build, navigate, debug, and maintain Python web applications without leaving Visual Studio Code.

## Flaxon VS Code Extension Cheat Sheet

A quick reference for the most commonly used features of the **Flaxon VS Code Extension**.

---

## 🚀 Commands

Open the **Command Palette** (`Ctrl+Shift+P`) and run:

| Command | Description |
| --- | --- |
| **Flaxon: Create Project** | Create a new Flaxon project |
| **Flaxon: Run App** | Run the current Flaxon application |
| **Flaxon: Debug App** | Launch the debugger |
| **Flaxon: Generate Route** | Create a new route |
| **Flaxon: Generate Schema** | Generate a validation schema |
| **Flaxon: Generate Plugin** | Generate a plugin |
| **Flaxon: Show Routes** | Open the Route Explorer |
| **Flaxon: Restart Language Server** | Restart the language server |
| **Flaxon: Open Documentation** | Open the Flaxon documentation |

---

## ⌨️ Keyboard Shortcuts

| Shortcut | Action |
| --- | --- |
| `Ctrl+Shift+P` | Open Command Palette |
| `Ctrl+Shift+R` | Show Route Explorer |
| `Ctrl+Shift+F5` | Run Flaxon Application |
| `Ctrl+Shift+U` | Open Output Panel |
| `Ctrl+Shift+E` | Open Explorer |
| `Ctrl+S` | Save file (refreshes routes) |

---

## 📁 Route Explorer

Displays all discovered routes.

```
Flaxon Routes
├── app.py
│   ├── GET /
│   ├── POST /login
│   └── GET /users
├── api.py
│   ├── GET /api/posts
│   └── POST /api/posts
└── admin.py
    └── GET /admin
```

#### Method Colors

| Method | Color |
| --- | --- |
| GET | 🟢 |
| POST | 🟠 |
| PUT | 🔵 |
| DELETE | 🔴 |
| PATCH | 🟣 |
| WebSocket | 🔷 |

---

## ⚡ CodeLens

Appears above route handlers.

```
@app.get("/users")
# ▶ Run    🐛 Debug    📍 References
async def get_users():
    ...
```

Available actions:

* ▶ Run
* 🐛 Debug
* 📍 Find References

---

## 💡 IntelliSense

Type:

```
@app.
```

Suggestions:

```
get
post
put
delete
patch
websocket
```

Other completions:

```
fields.
```

```
String
Integer
Float
Boolean
Email
Choice
UUID
DateTime
```

---

## 📝 Snippets

| Trigger | Generates |
| --- | --- |
| `froute` | GET Route |
| `fpost` | POST Route |
| `fws` | WebSocket Route |
| `fschema` | Schema |
| `fvalidation` | Validation Route |
| `fmiddleware` | Middleware |
| `fplugin` | Plugin |
| `ftest` | Test |

Example:

```
froute + Tab
```

↓

```
@app.get("/api/users")
async def get_users(request):
    return {"users": []}
```

---

## 🔎 Hover Documentation

Hover over:

* `@app.get`
* `@app.post`
* `Schema`
* `fields.StrField`
* `HTTPException`

to view documentation.

---

## 🐛 Diagnostics

The extension checks for:

* Missing imports
* Missing `app = Flaxon()`
* Non-async route handlers
* Missing return values
* Missing WebSocket `accept()`
* Invalid schemas
* Invalid decorators

---

## ▶ Running Your App

Command Palette:

```
Flaxon: Run App
```

or

```
Ctrl+Shift+F5
```

---

## 🐞 Debugging

Run:

```
Flaxon: Debug App
```

Supports:

* Breakpoints
* Variable inspection
* Watch expressions
* Call stack
* Exceptions

---

## 🔧 Generate Code

Available generators:

* Project
* Route
* Schema
* Plugin

---

## ⚙️ Important Settings

```
{
    "flaxon.entryPoint": "app:app",
    "flaxon.enableRouteExplorer": true,
    "flaxon.enableCodeLens": true,
    "flaxon.enableDiagnostics": true,
    "flaxon.enableCompletions": true,
    "flaxon.debug.reload": true,
    "flaxon.snippets.enable": true
}
```

---

## 📊 Status Bar

| Icon | Meaning |
| --- | --- |
| ✅ Flaxon | Ready |
| 🔄 Flaxon | Language Server Starting |
| ❌ Flaxon | Error |

---

## 📂 Supported Project Files

The extension activates automatically when it detects:

```
app.py
main.py
run.py
flaxon.py
```

---

## 🚀 Development Workflow

```
Create Project
      │
      ▼
Write Routes
      │
      ▼
Use Snippets
      │
      ▼
View Route Explorer
      │
      ▼
Run Application
      │
      ▼
Debug
      │
      ▼
Test
      │
      ▼
Commit
```

---

## 🛠 Troubleshooting

| Problem | Solution |
| --- | --- |
| Extension not activating | Open a Python file |
| No routes | Save file |
| No CodeLens | Enable `flaxon.enableCodeLens` |
| No completions | Enable `flaxon.enableCompletions` |
| LSP stopped | Run **Flaxon: Restart Language Server** |
| Debug not working | Install the Python extension |

---

## 📦 Recommended Extensions

| Extension | Purpose |
| --- | --- |
| Python | Python support |
| Pylance | IntelliSense |
| GitHub Pull Requests | Git integration |
| Error Lens | Better diagnostics |
| Better Comments | Comment highlighting |

---

## ✅ Best Practices

* Keep Route Explorer open.
* Use snippets whenever possible.
* Save files frequently.
* Enable diagnostics.
* Restart the Language Server if IntelliSense stops.
* Use CodeLens to run and debug routes quickly.

---

### Quick Reference

| Feature | Shortcut / Command |
| --- | --- |
| Command Palette | `Ctrl+Shift+P` |
| Route Explorer | `Ctrl+Shift+R` |
| Run App | `Ctrl+Shift+F5` |
| Output Panel | `Ctrl+Shift+U` |
| Restart Language Server | `Flaxon: Restart Language Server` |
| Create Project | `Flaxon: Create Project` |

---

Happy coding with **Flaxon**! 🚀
