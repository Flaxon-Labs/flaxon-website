# Lesson 25: Resources, fields and filters

## What you will build

Projects and tasks in Admin, with search and a filter.

## New words

* **Resource**: a model that Admin manages.
* **Filter**: a way to narrow the list.

## Code

Replace `admin.py`:

```python
"""Only explicitly registered models appear in Admin."""

from models import Project, ProjectNote, Task

def register(admin):
    admin.register(
        ProjectNote,
        list_display=["id", "title", "created_at"],
        search_fields=["title", "body"],
        ordering=["-created_at"],
    )
    admin.register(Project, list_display=["id", "name"], search_fields=["name"])
    admin.register(
        Task,
        list_display=["id", "title", "done"],
        search_fields=["title"],
        list_filter=["done"],
        ordering=["-id"],
    )
```

`User` and `Session` are left out on purpose, so password hashes never appear here.

## Run it

Restart the server and open **Tasks** in Admin. Search by title, or filter by **done**.

## If it breaks

* **A model is missing.** Register it and restart.
* **`check` fails.** A name in a list is misspelled. Run `python management.py check`.
* **Adding a task fails.** Create a project first.

## Exercise

Make project lists sort by name.

Show a solution

```python
admin.register(Project, list_display=["id", "name"], search_fields=["name"], ordering=["name"])
```

## Recap

`list_display`, `search_fields` and `list_filter` shape each list.

Mark as done [All lessons](index.html)

[Download this lesson's code](../../downloads/learn/lesson-25.zip)
