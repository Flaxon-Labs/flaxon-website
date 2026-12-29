from flaxon import Flaxon, RedirectResponse, Request
from flaxon.jinax import Jinax

app = Flaxon("tasks")
app.use_templates(Jinax("templates", auto_reload=True))

TASKS = ["Learn Flaxon"]


@app.get("/")
async def home():
    return await app.jinax.render_response("tasks.html", {"heading": "My tasks", "tasks": TASKS})


@app.post("/add")
async def add(request: Request):
    form = await request.form()
    title = form.get("title", "").strip()
    if title:
        TASKS.append(title[:50])
    return RedirectResponse("/", status_code=303)
