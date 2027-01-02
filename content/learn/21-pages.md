# Lesson 21: Pages and navigation

## What you will build
Two pages that switch without a full reload.

## New words
- **Router view**: the place where the current page is drawn.
- **File-based route**: the file name decides the address. `pages/About.html` is `/about`.

## Code
Keep `ui-app`, and add a folder `ui/pages`. `app.py`:

```python
@@file app.py@@
```

`ui/app.html`:

```html
@@file ui/app.html@@
```

`ui/pages/Home.html`:

```html
@@file ui/pages/Home.html@@
```

`ui/pages/About.html`:

```html
@@file ui/pages/About.html@@
```

## Run it
From the `ui-app` folder:

```bash
flaxon run app:app --reload
```

Open `http://127.0.0.1:8000`. Click **About** and **Home**.

The server replies:

```text
@@file output.txt@@
```

## If it breaks
- **`404` after a reload.** Every page address also needs a Flaxon route that returns the app.
- **The whole page reloads.** The link needs `data-teloce-link`.
- **A page stays empty.** `app.html` needs `data-teloce-router-view`.

## Exercise
Add a **Help** page at `/help`.

<details markdown="1">
<summary>Show a solution</summary>

Create `ui/pages/Help.html`, add the link, and add `@app.get("/help")` above the function.

</details>

## Recap
Files in `pages` become pages. Flaxon serves the app, and Teloce switches the view. Next, [lesson 22](22-accounts.html): users.
