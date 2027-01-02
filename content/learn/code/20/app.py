from pathlib import Path

from flaxon import Flaxon, JSONResponse, Request
from flaxon.validation import Schema, StrField

app = Flaxon("tasks")
app.use_teloce(project_root=Path(__file__).parent, ui_dir="ui", title="Tasks")

TASKS = ["Learn Flaxon"]


class NewTask(Schema):
    title = StrField(required=True, min_length=1, max_length=50)


@app.get("/api/tasks")
async def list_tasks():
    return {"items": TASKS}


@app.post("/api/tasks")
async def add_task(data: NewTask):
    TASKS.append(data.title)
    return JSONResponse({"title": data.title}, status_code=201)


@app.get("/")
async def home(request: Request):
    return await request.compile("app.html")
