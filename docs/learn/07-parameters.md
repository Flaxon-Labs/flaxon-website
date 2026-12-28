# Lesson 7: Parts of an address: parameters and query strings

## What you will build

Routes that read values from the address.

## New words

* **Path parameter**: a changing part of the address, such as the `7` in `/tasks/7`.
* **Query string**: extra values after `?`, such as `?name=Ana`.

## Code

`app.py`:

```python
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
```

`<int:task_id>` accepts whole numbers only. `page: int = 1` reads `?page=` and uses `1` when it is missing.

## Run it

Start the server from the folder that holds `app.py`:

```bash
flaxon run app:app --reload
```

Open these addresses at `http://127.0.0.1:8000`. The status code and reply should match:

```text
GET /tasks/7 -> 200 {"id":7}
GET /tasks/abc -> 404 {"error":{"code":"FX-HTTP-404","message":"Not found"}}
GET /hello?name=Ana -> 200 {"hello":"Ana"}
GET /pages -> 200 {"page":1}
GET /pages?page=two -> 422 {"error":{"code":"FX-VAL-001","message":"Request validation failed.","fields":{"page":["Invalid value for query parameter 'page'."]}}}
```

## If it breaks

* **`404` for `/tasks/abc`.** `<int:...>` matches numbers only.
* **`422` for `?page=two`.** `page` must be a number.
* **The function complains about an argument.** The name in `<...>` must match the argument name.

## Exercise

Add `/square/<int:n>` that returns `n` times `n`.

Show a solution

```python
@app.get("/square/<int:n>")
async def square(n: int):
    return {"result": n * n}
```

## Recap

Path parameters identify one thing. Query strings adjust what you get.

Mark as done [All lessons](index.html)

[Download this lesson's code](../../downloads/learn/lesson-07.zip)
