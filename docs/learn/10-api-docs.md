# Lesson 10: Try your API at /docs

## What you will build

A page that lists your routes and lets you send requests.

## New words

* **API**: the addresses a program can call.
* **OpenAPI**: a standard description of an API. `/docs` is drawn from it.

## Code

`app.py`:

```python
from flaxon import Flaxon, JSONResponse
from flaxon.validation import Schema, StrField

app = Flaxon("tasks", openapi=True)

class NewTask(Schema):
    title = StrField(required=True, min_length=1, max_length=50)

@app.post("/tasks")
async def create_task(data: NewTask):
    return JSONResponse({"title": data.title}, status_code=201)
```

Only `openapi=True` is new.

## Run it

Start the server from the folder that holds `app.py`:

```bash
flaxon run app:app --reload
```

Open these addresses at `http://127.0.0.1:8000`. The status code and reply should match:

```text
POST /tasks -> 201 {"title":"Buy milk"}
GET /openapi.json -> 200
GET /docs -> 200
```

Then open `http://127.0.0.1:8000/docs`. Click **POST /tasks**, **Try it out**, type a title and click **Execute**.

![The /docs page listing the routes](../../assets/images/learn/docs-page.png)

## If it breaks

* **`/docs` shows 404.** Check that the app has `openapi=True`.
* **The page is blank.** Reload, and look at the terminal for errors.
* **Your new route is missing.** Save the file. `--reload` restarts the server.

## Exercise

Add a `GET /tasks` route and find it on `/docs`.

Show a solution

```python
@app.get("/tasks")
async def list_tasks():
    return {"items": []}
```

## Recap

`/docs` is the quickest way to try your app.

Mark as done [All lessons](index.html)

[Download this lesson's code](../../downloads/learn/lesson-10.zip)
