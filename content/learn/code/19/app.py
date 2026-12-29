from pathlib import Path

from flaxon import Flaxon, Request

app = Flaxon("tasks")
app.use_teloce(project_root=Path(__file__).parent, ui_dir="ui", title="Tasks")


@app.get("/")
async def home(request: Request):
    return await request.compile("app.html", {"owner": "Ana"})
