# Lesson 23: Users see only their own data

## What you will build

Every project has an owner, and nobody else can touch it.

## New words

* **Authentication**: who are you?
* **Authorization**: are you allowed to do this?

## Code

In `models.py`, give `Project` an owner and `Task` a creation time:

```python
    # in Project
    owner = fields.ForeignKeyField("models.User", related_name="projects", on_delete=fields.CASCADE)

    # in Task
    created_at = fields.DatetimeField(auto_now_add=True)
```

Replace `modules/tasks/module.py`:

```python
from flaxon import JSONResponse, Request
from flaxon.exceptions import NotFound
from flaxon.modules import FlaxonModule
from flaxon.validation import BoolField, Schema, StrField

from models import Project, Task
from security import check_source, require_user

tasks = FlaxonModule("tasks")

class NewProject(Schema):
    name = StrField(required=True, min_length=1, max_length=120)

class NewTask(Schema):
    title = StrField(required=True, min_length=1, max_length=200)

class TaskChange(Schema):
    done = BoolField(required=True)

async def own_project(user, project_id):
    project = await Project.filter(id=project_id, owner_id=user.id).first()
    if project is None:
        raise NotFound("Project not found.")
    return project

async def own_task(user, task_id):
    task = await Task.filter(id=task_id, project__owner_id=user.id).first()
    if task is None:
        raise NotFound("Task not found.")
    return task

@tasks.get("/projects")
async def list_projects(request: Request):
    user = await require_user(request)
    return {"items": await Project.filter(owner_id=user.id).order_by("id").values("id", "name")}

@tasks.post("/projects")
async def create_project(request: Request, data: NewProject):
    check_source(request)
    user = await require_user(request)
    project = await Project.create(owner=user, name=data.name)
    return JSONResponse({"id": project.id, "name": project.name}, status_code=201)

@tasks.get("/projects/<int:project_id>")
async def project_tasks(request: Request, project_id: int):
    await own_project(await require_user(request), project_id)
    return {"items": await Task.filter(project_id=project_id).order_by("id").values("id", "title", "done")}

@tasks.post("/projects/<int:project_id>")
async def create_task(request: Request, project_id: int, data: NewTask):
    check_source(request)
    await own_project(await require_user(request), project_id)
    task = await Task.create(project_id=project_id, title=data.title)
    return JSONResponse({"id": task.id, "title": task.title}, status_code=201)

@tasks.patch("/<int:task_id>")
async def change_task(request: Request, task_id: int, data: TaskChange):
    check_source(request)
    task = await own_task(await require_user(request), task_id)
    task.done = data.done
    await task.save()
    return {"id": task.id, "done": task.done}

@tasks.delete("/<int:task_id>")
async def delete_task(request: Request, task_id: int):
    check_source(request)
    task = await own_task(await require_user(request), task_id)
    await task.delete()
    return {"deleted": task_id}
```

## Run it

Old rows have no owner, so reset your practice database as in lesson 15 (delete `data/app.sqlite3` and the numbered migration files; this erases data). Then migrate and start the server.

A test with two users, Ana and Ben, gets:

```text
POST /api/auth/register -> 201
POST /api/auth/register -> 201
ana: POST /api/tasks/projects -> 201
ana: POST /api/tasks/projects/1 -> 201
ana: GET /api/tasks/projects/1 -> 200
ben: GET /api/tasks/projects/1 -> 404
ben: POST /api/tasks/projects/1 -> 404
ben: PATCH /api/tasks/1 -> 404
ben: DELETE /api/tasks/1 -> 404
GET /api/tasks/projects -> 401
```

Ben gets `404`, not `403`, so he cannot even learn that the project exists.

## If it breaks

* **`no such column: owner_id`.** Reset and migrate again.
* **`401` everywhere.** Sign in first.
* **You see another user's data.** A query is missing its owner filter.

## Exercise

Add a route that renames one of your own projects.

Show a solution

```python
@tasks.patch("/projects/<int:project_id>")
async def rename_project(request: Request, project_id: int, data: NewProject):
    check_source(request)
    project = await own_project(await require_user(request), project_id)
    project.name = data.name
    await project.save()
    return {"id": project.id, "name": project.name}
```

## Recap

Filter **every** query by the signed-in user, on the server. Never trust an owner id sent by the browser.

Mark as done [All lessons](index.html)

[Download this lesson's code](../../downloads/learn/lesson-23.zip)
