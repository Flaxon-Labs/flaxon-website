from flaxon import Flaxon, Request

app = Flaxon("tasks")


@app.get("/tasks/<int:task_id>")
async def one_task(task_id: int):
    return {"id": task_id}


@app.get("/hello")
async def hello(request: Request):
    return {"hello": request.query.get("name", "friend")}


@app.get("/pages")
async def pages(page: int = 1):
    return {"page": page}
