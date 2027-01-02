# Lesson 21: Pages and navigation

## What you will build

Two pages that switch without a full reload.

## New words

* **Router view**: the place where the current page is drawn.
* **File-based route**: the file name decides the address. `pages/About.html` is `/about`.

## Code

Keep `ui-app`, and add a folder `ui/pages`. `app.py`:

```python
from pathlib import Path

from flaxon import Flaxon, Request

app = Flaxon("tasks")
app.use_teloce(project_root=Path(__file__).parent, ui_dir="ui", title="Tasks")

@app.get("/")
@app.get("/about")
async def pages(request: Request):
    return await request.compile("app.html")
```

`ui/app.html`:

```html
<template>
  <div>
    <nav>
      <a href="/" data-teloce-link>Home</a>
      <a href="/about" data-teloce-link>About</a>
    </nav>
    <main data-teloce-router-view></main>
  </div>
</template>
```

`ui/pages/Home.html`:

```html
<template>
  <h1>Home</h1>
</template>
```

`ui/pages/About.html`:

```html
<template>
  <h1>About this app</h1>
</template>
```

## Run it

From the `ui-app` folder:

```bash
flaxon run app:app --reload
```

Open `http://127.0.0.1:8000`. Click **About** and **Home**.

The server replies:

```text
GET / -> 200
GET /about -> 200
GET /nope -> 404
```

## If it breaks

* **`404` after a reload.** Every page address also needs a Flaxon route that returns the app.
* **The whole page reloads.** The link needs `data-teloce-link`.
* **A page stays empty.** `app.html` needs `data-teloce-router-view`.

## Exercise

Add a **Help** page at `/help`.

Show a solution

Create `ui/pages/Help.html`, add the link, and add `@app.get("/help")` above the function.

## Recap

Files in `pages` become pages. Flaxon serves the app, and Teloce switches the view. Next, [lesson 22](22-accounts.html): users.

Mark as done [All lessons](index.html)

[Download this lesson's code](../../downloads/learn/lesson-21.zip)
