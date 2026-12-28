# Lesson 14: Create, read, update and delete

## What you will build

A working task API that saves to the database.

## New words

* **CRUD**: Create, Read, Update, Delete: the four basic actions.
* **await**: needed on every database call.

## Code

Create the folder `modules/tasks` with an empty file `__init__.py`, and `module.py`:

```python
from flaxon import JSONResponse
from flaxon.exceptions import NotFound
from flaxon.modules import FlaxonModule
from flaxon.validation import BoolField, Schema, StrField

from models import Task

tasks = FlaxonModule("tasks")

class NewTask(Schema):
    title = StrField(required=True, min_length=1, max_length=200)

class TaskChange(Schema):
    done = BoolField(required=True)

@tasks.get("/")
async def list_tasks():
    return {"items": await Task.all().order_by("id").values("id", "title", "done")}

@tasks.post("/")
async def create_task(data: NewTask):
    task = await Task.create(title=data.title)
    return JSONResponse({"id": task.id, "title": task.title}, status_code=201)

@tasks.patch("/<int:task_id>")
async def change_task(task_id: int, data: TaskChange):
    changed = await Task.filter(id=task_id).update(done=data.done)
    if not changed:
        raise NotFound("Task not found.")
    return {"id": task_id, "done": data.done}

@tasks.delete("/<int:task_id>")
async def delete_task(task_id: int):
    if not await Task.filter(id=task_id).delete():
        raise NotFound("Task not found.")
    return {"deleted": task_id}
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
POST /api/tasks/ -> 201 {"id":1,"title":"Buy milk"}
GET /api/tasks/ -> 200 {"items":[{"id":1,"title":"Buy milk","done":false}]}
PATCH /api/tasks/1 -> 200 {"id":1,"done":true}
DELETE /api/tasks/1 -> 200 {"deleted":1}
DELETE /api/tasks/1 -> 404 {"error":{"code":"FX-HTTP-404","message":"Task not found."}}
```

## If it breaks

* **`404` on `/api/tasks/`.** Check the two lines in `app.py`.
* **`no such table: tasks`.** Run `migrate`.
* **You see `<coroutine object>`.** Add `await`.

## Exercise

Add `GET /open` that returns only tasks that are not done.

Show a solution

```python
@tasks.get("/open")
async def open_tasks():
    return {"items": await Task.filter(done=False).values("id", "title")}
```

## Recap

`create`, `filter`, `update` and `delete` cover CRUD. These routes have no login yet: lessons 22 and 23 add it, so do not publish this version.

Mark as done [All lessons](index.html)

[Download this lesson's code](../../downloads/learn/lesson-14.zip)
