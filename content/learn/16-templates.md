# Lesson 16: Pages with Jinax templates

## What you will build
An HTML page filled in by Python.

## New words
- **Template**: an HTML file with gaps that Python fills.
- **Escaping**: showing `<` and `>` as text, so input cannot become code.

## Code
In `flaxon-course`, make a new folder `pages` with a `templates` folder inside. Create `pages/templates/tasks.html`:

```html
@@file templates/tasks.html@@
```

`pages/app.py`:

```python
@@file app.py@@
```

## Run it
From the `pages` folder:

```bash
flaxon run app:app --reload
```

Open `http://127.0.0.1:8000`. The HTML behind the page includes:

```text
@@file output.txt@@
```

The `<b>` shows as text. Jinax escaped it.

## If it breaks
- **Template not found.** Run the command from the `pages` folder, and check the `templates` spelling.
- **The list is empty.** The names in the template must match the names in the dictionary.
- **`jinja` syntax error.** Every `{% for %}` needs `{% endfor %}`.

## Exercise
Show the number of tasks under the heading.

<details markdown="1">
<summary>Show a solution</summary>

```html
<p>{{ tasks|length }} tasks</p>
```

</details>

## Recap
Python gives data to a template, and the template makes HTML.
