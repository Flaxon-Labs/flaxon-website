from flaxon import Flaxon, JSONResponse
from flaxon.validation import Schema, StrField

app = Flaxon("tasks", openapi=True)


class NewTask(Schema):
    title = StrField(required=True, min_length=1, max_length=50)


@app.post("/tasks")
async def create_task(data: NewTask):
    return JSONResponse({"title": data.title}, status_code=201)
