# Lesson 17: Forms

## What you will build

A form that adds a task.

## New words

* **Form**: HTML that sends what you typed.
* **Redirect**: a reply that sends the browser to another address. It stops a refresh from sending the form twice.

## Code

Keep the `pages` folder. Add the form to the end of `templates/tasks.html`:

```html
<!doctype html>
<title>Tasks</title>
<h1>{{ heading }}</h1>
<ul>
  {% for task in tasks %}
  <li>{{ task }}</li>
  {% endfor %}
</ul>
<form method="post" action="/add">
  <label>New task <input name="title" required maxlength="50"></label>
  <button>Add</button>
</form>
```

Replace `app.py`:

```python
from flaxon import Flaxon, RedirectResponse, Request
from flaxon.jinax import Jinax

app = Flaxon("tasks")
app.use_templates(Jinax("templates", auto_reload=True))

TASKS = ["Learn Flaxon"]

@app.get("/")
async def home():
    return await app.jinax.render_response("tasks.html", {"heading": "My tasks", "tasks": TASKS})

@app.post("/add")
async def add(request: Request):
    form = await request.form()
    title = form.get("title", "").strip()
    if title:
        TASKS.append(title[:50])
    return RedirectResponse("/", status_code=303)
```

## Run it

```bash
flaxon run app:app --reload
```

Type a task and click **Add**. Behind the scenes:

```text
POST /add -> 303
tasks -> ['Learn Flaxon', 'Buy milk']
```

Tasks live in memory, so they disappear when the server restarts.

**Do not publish this yet.** The form has no login and no protection against forged submissions (CSRF).

## If it breaks

* **`405`.** The form's `action` must match the `POST` route.
* **Nothing is added.** The input needs `name="title"`.
* **An error mentioning multipart.** Install with `"flaxon[standard]"`.

## Exercise

Ignore a task that is already in the list.

Show a solution

```python
if title and title not in TASKS:
    TASKS.append(title[:50])
```

## Recap

A form sends data with `POST`, your route reads it and redirects. Next, lessons 18 onwards are not written yet: see the [full-stack course](../fullstack/index.html).

Mark as done [All lessons](index.html)

[Download this lesson's code](../../downloads/learn/lesson-17.zip)
