# Lesson 28: Modules

## What you will build

A feature kept in its own file.

## New words

* **Module**: a group of routes that you attach to the app.
* **Prefix**: the start of the address for every route in it.

## Code

`notes.py`:

```python
from flaxon.modules import FlaxonModule

notes = FlaxonModule("notes")

@notes.get("/")
async def list_notes():
    return {"items": ["Buy milk"]}
```

`app.py`:

```python
from flaxon import Flaxon

from notes import notes

app = Flaxon("tasks")
app.mount_module(notes, prefix="/api/notes")
```

## Run it

Make a new folder `modules-demo` for this lesson. From inside it:

```bash
flaxon run app:app --reload
```

A script that calls it gets:

```text
GET /api/notes/ -> 200
GET /notes/ -> 404
```

## If it breaks

* **`404`.** Check the prefix and the trailing slash.
* **`ImportError`.** The two files must be in the same folder.
* **Routes missing.** You forgot `mount_module`.

## Exercise

Add a `/count` route to the module.

Show a solution

```python
@notes.get("/count")
async def count():
    return {"count": 1}
```

## Recap

One folder or file per feature, mounted once.

Mark as done [All lessons](index.html)

[Download this lesson's code](../../downloads/learn/lesson-28.zip)
