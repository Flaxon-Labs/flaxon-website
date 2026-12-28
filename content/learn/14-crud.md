# Lesson 14: Create, read, update and delete

## What you will build
A working task API that saves to the database.

## New words
- **CRUD**: Create, Read, Update, Delete: the four basic actions.
- **await**: needed on every database call.

## Code
Create the folder `modules/tasks` with an empty file `__init__.py`, and `module.py`:

```python
@@file modules/tasks/module.py@@
```

Connect the module in `app.py`. Add the import with the other imports:

```python
from modules.tasks.module import tasks
```

Inside `create_app()`, under the line that mounts `welcome`, add:

```python
    app.mount_module(tasks, prefix="/api/tasks")
```

## Run it
```bash
python management.py runserver
```

Open `http://127.0.0.1:8000/docs` and use **Try it out** on the `/api/tasks` routes, in this order. You should get:

```text
@@file output.txt@@
```

## If it breaks
- **`404` on `/api/tasks/`.** Check the two lines in `app.py`.
- **`no such table: tasks`.** Run `migrate`.
- **You see `<coroutine object>`.** Add `await`.

## Exercise
Add `GET /open` that returns only tasks that are not done.

<details markdown="1">
<summary>Show a solution</summary>

```python
@tasks.get("/open")
async def open_tasks():
    return {"items": await Task.filter(done=False).values("id", "title")}
```

</details>

## Recap
`create`, `filter`, `update` and `delete` cover CRUD. These routes have no login yet: lessons 22 and 23 add it, so do not publish this version.
