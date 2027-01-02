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
