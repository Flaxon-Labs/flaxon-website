# Lesson 8: Status codes and errors

## What you will build

An app that says clearly what happened.

## New words

* **JSONResponse**: a reply where you choose the status code.
* **Exception**: Python's way of signalling a problem. `raise` sends one.

## Code

`app.py`:

```python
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
```

## Run it

Start the server from the folder that holds `app.py`:

```bash
flaxon run app:app --reload
```

Open these addresses at `http://127.0.0.1:8000`. The status code and reply should match:

```text
GET /tasks/1 -> 200 {"id":1,"title":"Learn Flaxon"}
GET /tasks/2 -> 404 {"error":{"code":"FX-HTTP-404","message":"That task does not exist."}}
GET /created -> 201 {"saved":true}
```

## If it breaks

* **`NameError: NotFound`.** Add it to your imports.
* **`500` error.** Read the terminal. The last lines name the problem.
* **The status is always 200.** Use `JSONResponse(..., status_code=...)` or raise an error.

## Exercise

Return `404` for any task number above 100.

Show a solution

```python
if task_id > 100:
    raise NotFound("That task does not exist.")
```

## Recap

`200` for success, `201` for created, `404` for missing.

Mark as done [All lessons](index.html)

[Download this lesson's code](../../downloads/learn/lesson-08.zip)
