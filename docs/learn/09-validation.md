# Lesson 9: Check the input

## What you will build

A route that accepts new tasks and rejects bad ones.

## New words

* **Schema**: a description of the data you accept.
* **Validation**: checking data before you use it.

## Code

`app.py`:

```python
from flaxon import Flaxon, JSONResponse
from flaxon.validation import Schema, StrField

app = Flaxon("tasks")

class NewTask(Schema):
    title = StrField(required=True, min_length=1, max_length=50)

@app.post("/tasks")
async def create_task(data: NewTask):
    return JSONResponse({"title": data.title}, status_code=201)
```

Because `data` is typed as `NewTask`, Flaxon reads the JSON body, checks it, and only then runs your function.

## Run it

Start the server from the folder that holds `app.py`:

```bash
flaxon run app:app --reload
```

Open these addresses at `http://127.0.0.1:8000`. The status code and reply should match:

```text
POST /tasks -> 201 {"title":"Buy milk"}
POST /tasks -> 422 {"error":{"code":"FX-VAL-001","message":"Request validation failed.","fields":{"title":["This field is required."]}}}
```

A browser address bar only sends `GET`. Use the `/docs` page from the next lesson to send `POST` requests.

## If it breaks

* **`422` with `This field is required.`** The JSON has no `title`.
* **`400` about valid JSON.** Use double quotes, and no comma after the last item.
* **`405`.** You sent `GET` to a route that only accepts `POST`.

## Exercise

Add an optional `notes` field of up to 200 characters.

Show a solution

```python
notes = StrField(max_length=200)
```

## Recap

Describe the data once and let Flaxon reject the rest.

Mark as done [All lessons](index.html)

[Download this lesson's code](../../downloads/learn/lesson-09.zip)
