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
