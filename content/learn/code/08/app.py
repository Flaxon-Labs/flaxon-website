from flaxon import Flaxon, JSONResponse
from flaxon.exceptions import NotFound

app = Flaxon("tasks")

TASKS = {1: "Learn Flaxon"}


@app.get("/tasks/<int:task_id>")
async def one_task(task_id: int):
    if task_id not in TASKS:
        raise NotFound("That task does not exist.")
    return {"id": task_id, "title": TASKS[task_id]}


@app.get("/created")
async def created():
    return JSONResponse({"saved": True}, status_code=201)
