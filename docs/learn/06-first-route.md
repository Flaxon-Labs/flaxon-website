# Lesson 6: Your first route

## What you will build

A web app with one page that answers with JSON.

## New words

* **App**: the object that receives requests.
* **Route**: the link between an address and a function.

## Code

`app.py`:

```python
from flaxon import Flaxon

app = Flaxon("tasks")

@app.get("/")
async def home():
    return {"message": "Hello, Flaxon!"}
```

## Run it

Start the server from the folder that holds `app.py`:

```bash
flaxon run app:app --reload
```

Open these addresses at `http://127.0.0.1:8000`. The status code and reply should match:

```text
GET / -> 200 {"message":"Hello, Flaxon!"}
GET /missing -> 404 {"error":{"code":"FX-HTTP-404","message":"Not found"}}
```

Press `Ctrl+C` to stop the server.

## If it breaks

* **`Address already in use`.** Another server is running. Stop it, or add `--port 8001`.
* **`404 Not found`.** No route matches that address.
* **`Could not import module "app"`.** Run the command in the folder that contains `app.py`.

## Exercise

Add an `/about` route that returns your name.

Show a solution

```python
@app.get("/about")
async def about():
    return {"name": "Ana"}
```

## Recap

Return a dictionary and Flaxon sends it as JSON.

Mark as done [All lessons](index.html)

[Download this lesson's code](../../downloads/learn/lesson-06.zip)
