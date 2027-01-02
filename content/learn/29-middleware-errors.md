# Lesson 29: Middleware and error handling

## What you will build
Code that runs around every request, and clear errors.

## New words
- **Middleware**: a wrapper around every request.
- **ASGI**: the standard way Python web servers talk to apps.

## Code
`app.py`:

```python
@@file app.py@@
```

## Run it
Make a new folder `middleware-demo` for this lesson. From inside it:

```bash
flaxon run app:app --reload
```

Open `/divide/4` and `/divide/0`. A script that calls it gets:

```text
@@file output.txt@@
```

## If it breaks
- **Every request fails.** The middleware must `await self.app(...)`.
- **No header.** Check `add_middleware`.
- **`500` instead of `400`.** Raise a Flaxon exception for expected problems.

## Exercise
Return `400` for numbers above 1000.

<details markdown="1">
<summary>Show a solution</summary>

```python
if number > 1000:
    raise BadRequest("Too large.")
```

</details>

## Recap
Raise errors for bad requests. Use middleware for work every request needs.
