# Lesson 33: Testing

## What you will build

Tests that check your app without a server.

## New words

* **Test**: code that checks other code.
* **assert**: fails the test if something is not true.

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

`test_app.py`:

```python
from flaxon.testing import TestClient

from app import app

client = TestClient(app)

def test_creates_a_task():
    response = client.post("/tasks", json_data={"title": "Buy milk"})
    assert response.status_code == 201
    assert response.json() == {"title": "Buy milk"}

def test_refuses_an_empty_title():
    assert client.post("/tasks", json_data={"title": ""}).status_code == 422
```

## Run it

```bash
python -m pip install pytest
python -m pytest -q
```

Both tests pass.

## If it breaks

* **`No module named pytest`.** Install it in the active environment.
* **No tests found.** File and function names start with `test_`.
* **`ModuleNotFoundError: app`.** Run from the folder that has `app.py`.

## Exercise

Test that a 51-character title is refused.

Show a solution

```python
def test_refuses_a_long_title():
    assert client.post("/tasks", json_data={"title": "x" * 51}).status_code == 422
```

## Recap

Test what should work and what should be refused.

Mark as done [All lessons](index.html)

[Download this lesson's code](../../downloads/learn/lesson-33.zip)
