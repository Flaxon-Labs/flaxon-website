# Lesson 29: Middleware and error handling

## What you will build

Code that runs around every request, and clear errors.

## New words

* **Middleware**: a wrapper around every request.
* **ASGI**: the standard way Python web servers talk to apps.

## Code

`app.py`:

```python
import time

from flaxon import Flaxon
from flaxon.exceptions import BadRequest

app = Flaxon("tasks")

class Timing:
    """Runs around every request and adds a response header."""

    def __init__(self, app):
        self.app = app

    async def __call__(self, scope, receive, send):
        start = time.perf_counter()

        async def send_with_time(message):
            if message["type"] == "http.response.start":
                seconds = f"{time.perf_counter() - start:.4f}"
                message["headers"] = [*message.get("headers", []), (b"x-seconds", seconds.encode())]
            await send(message)

        await self.app(scope, receive, send_with_time if scope["type"] == "http" else send)

app.add_middleware(Timing)

@app.get("/divide/<int:number>")
async def divide(number: int):
    if number == 0:
        raise BadRequest("You cannot divide by zero.")
    return {"result": 100 / number}
```

## Run it

Make a new folder `middleware-demo` for this lesson. From inside it:

```bash
flaxon run app:app --reload
```

Open `/divide/4` and `/divide/0`. A script that calls it gets:

```text
GET /divide/4 -> 200 timed: True
GET /divide/0 -> 400 timed: True
```

## If it breaks

* **Every request fails.** The middleware must `await self.app(...)`.
* **No header.** Check `add_middleware`.
* **`500` instead of `400`.** Raise a Flaxon exception for expected problems.

## Exercise

Return `400` for numbers above 1000.

Show a solution

```python
if number > 1000:
    raise BadRequest("Too large.")
```

## Recap

Raise errors for bad requests. Use middleware for work every request needs.

Mark as done [All lessons](index.html)

[Download this lesson's code](../../downloads/learn/lesson-29.zip)
