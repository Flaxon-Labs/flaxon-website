# Lesson 8: Status codes and errors

## What you will build
An app that says clearly what happened.

## New words
- **JSONResponse**: a reply where you choose the status code.
- **Exception**: Python's way of signalling a problem. `raise` sends one.

## Code
`app.py`:

```python
@@file app.py@@
```

## Run it
Start the server from the folder that holds `app.py`:

```bash
flaxon run app:app --reload
```

Open these addresses at `http://127.0.0.1:8000`. The status code and reply should match:

```text
@@file output.txt@@
```

## If it breaks
- **`NameError: NotFound`.** Add it to your imports.
- **`500` error.** Read the terminal. The last lines name the problem.
- **The status is always 200.** Use `JSONResponse(..., status_code=...)` or raise an error.

## Exercise
Return `404` for any task number above 100.

<details markdown="1">
<summary>Show a solution</summary>

```python
if task_id > 100:
    raise NotFound("That task does not exist.")
```

</details>

## Recap
`200` for success, `201` for created, `404` for missing.
