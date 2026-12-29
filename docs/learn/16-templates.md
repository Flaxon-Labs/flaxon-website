# Lesson 16: Pages with Jinax templates

## What you will build

An HTML page filled in by Python.

## New words

* **Template**: an HTML file with gaps that Python fills.
* **Escaping**: showing `<` and `>` as text, so input cannot become code.

## Code

In `flaxon-course`, make a new folder `pages` with a `templates` folder inside. Create `pages/templates/tasks.html`:

```html
<!doctype html>
<title>Tasks</title>
<h1>{{ heading }}</h1>
<ul>
  {% for task in tasks %}
  <li>{{ task }}</li>
  {% endfor %}
</ul>
```

`pages/app.py`:

```python
from flaxon import Flaxon
from flaxon.jinax import Jinax

app = Flaxon("tasks")
app.use_templates(Jinax("templates", auto_reload=True))

TASKS = ["Learn Flaxon", "<b>Try tags</b>"]

@app.get("/")
async def home():
    return await app.jinax.render_response("tasks.html", {"heading": "My tasks", "tasks": TASKS})
```

## Run it

From the `pages` folder:

```bash
flaxon run app:app --reload
```

Open `http://127.0.0.1:8000`. The HTML behind the page includes:

```text
GET / -> 200
GET / -> <h1>My tasks</h1>
GET / -> <li>Learn Flaxon</li>
GET / -> <li>&lt;b&gt;Try tags&lt;/b&gt;</li>
```

The `<b>` shows as text. Jinax escaped it.

## If it breaks

* **Template not found.** Run the command from the `pages` folder, and check the `templates` spelling.
* **The list is empty.** The names in the template must match the names in the dictionary.
* **`jinja` syntax error.** Every `{% for %}` needs `{% endfor %}`.

## Exercise

Show the number of tasks under the heading.

Show a solution

```html
<p>{{ tasks|length }} tasks</p>
```

## Recap

Python gives data to a template, and the template makes HTML.

Mark as done [All lessons](index.html)

[Download this lesson's code](../../downloads/learn/lesson-16.zip)
