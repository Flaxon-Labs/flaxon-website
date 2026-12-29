from flaxon import Flaxon
from flaxon.jinax import Jinax

app = Flaxon("tasks")
app.use_templates(Jinax("templates", auto_reload=True))

TASKS = ["Learn Flaxon", "<b>Try tags</b>"]


@app.get("/")
async def home():
    return await app.jinax.render_response("tasks.html", {"heading": "My tasks", "tasks": TASKS})
