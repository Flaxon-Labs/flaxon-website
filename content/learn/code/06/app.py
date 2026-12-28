from flaxon import Flaxon

app = Flaxon("tasks")


@app.get("/")
async def home():
    return {"message": "Hello, Flaxon!"}
