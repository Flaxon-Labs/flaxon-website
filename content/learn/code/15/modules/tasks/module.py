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
