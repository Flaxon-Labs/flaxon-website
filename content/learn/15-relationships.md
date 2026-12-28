# Lesson 15: Connect projects and tasks

## What you will build
Every task belongs to a project.

## New words
- **Foreign key**: a field that points to a row in another table.
- **One-to-many**: one project has many tasks.

## Code
In `models.py`, **replace** the `Task` class from lesson 13 with:

```python
@@file models_task.py@@
```

Replace `modules/tasks/module.py` with:

```python
@@file modules/tasks/module.py@@
```

## Run it
Your practice tasks have no project, so start with an empty database. Stop the server, delete `data/app.sqlite3` and the numbered files in `migrations/` (keep `__init__.py`). Only do this while practising: it erases data.

```bash
python management.py makemigrations
python management.py migrate
python management.py runserver
```

Send these requests. You should get:

```text
@@file output.txt@@
```

## If it breaks
- **`NOT NULL constraint failed`.** A task was saved without a project.
- **`404 Project not found.`** Create the project first and use its id.
- **Errors about old columns.** Repeat the reset steps above.

## Exercise
Add `done` to the tasks returned for a project.

<details markdown="1">
<summary>Show a solution</summary>

Change `.values("id", "title")` to `.values("id", "title", "done")`.

</details>

## Recap
A foreign key links rows. `filter(project_id=...)` fetches one project's tasks. Next, lessons 16 to 21 add pages. Until they are written, use the [full-stack course](../fullstack/index.html).
