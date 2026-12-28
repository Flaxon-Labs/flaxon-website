# Lesson 15: Connect projects and tasks

## What you will build

Every task belongs to a project.

## New words

* **Foreign key**: a field that points to a row in another table.
* **One-to-many**: one project has many tasks.

## Code

In `models.py`, **replace** the `Task` class from lesson 13 with:

```python
class Project(Model):
    id = fields.IntField(primary_key=True)
    name = fields.CharField(max_length=120)

    class Meta:
        table = "projects"

class Task(Model):
    id = fields.IntField(primary_key=True)
    project = fields.ForeignKeyField("models.Project", related_name="tasks", on_delete=fields.CASCADE)
    title = fields.CharField(max_length=200)
    done = fields.BooleanField(default=False)

    class Meta:
        table = "tasks"
```

Replace `modules/tasks/module.py` with:

```python
from flaxon import JSONResponse
from flaxon.exceptions import NotFound
from flaxon.modules import FlaxonModule
from flaxon.validation import Schema, StrField

from models import Project, Task

tasks = FlaxonModule("tasks")

class NewProject(Schema):
    name = StrField(required=True, min_length=1, max_length=120)

class NewTask(Schema):
    title = StrField(required=True, min_length=1, max_length=200)

@tasks.post("/projects")
async def create_project(data: NewProject):
    project = await Project.create(name=data.name)
    return JSONResponse({"id": project.id, "name": project.name}, status_code=201)

@tasks.post("/projects/<int:project_id>")
async def create_task(project_id: int, data: NewTask):
    if not await Project.filter(id=project_id).exists():
        raise NotFound("Project not found.")
    task = await Task.create(project_id=project_id, title=data.title)
    return JSONResponse({"id": task.id, "title": task.title}, status_code=201)

@tasks.get("/projects/<int:project_id>")
async def project_tasks(project_id: int):
    return {"items": await Task.filter(project_id=project_id).order_by("id").values("id", "title")}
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
POST /api/tasks/projects -> 201 {"id":1,"name":"Home"}
POST /api/tasks/projects/1 -> 201 {"id":1,"title":"Buy milk"}
GET /api/tasks/projects/1 -> 200 {"items":[{"id":1,"title":"Buy milk"}]}
POST /api/tasks/projects/9 -> 404 {"error":{"code":"FX-HTTP-404","message":"Project not found."}}
```

## If it breaks

* **`NOT NULL constraint failed`.** A task was saved without a project.
* **`404 Project not found.`** Create the project first and use its id.
* **Errors about old columns.** Repeat the reset steps above.

## Exercise

Add `done` to the tasks returned for a project.

Show a solution

Change `.values("id", "title")` to `.values("id", "title", "done")`.

## Recap

A foreign key links rows. `filter(project_id=...)` fetches one project's tasks. Next, lessons 16 to 21 add pages. Until they are written, use the [full-stack course](../fullstack/index.html).

Mark as done [All lessons](index.html)

[Download this lesson's code](../../downloads/learn/lesson-15.zip)
