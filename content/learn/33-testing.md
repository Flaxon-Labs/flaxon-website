# Lesson 33: Testing

## What you will build
Tests that check your app without a server.

## New words
- **Test**: code that checks other code.
- **assert**: fails the test if something is not true.

## Code
`app.py`:

```python
@@file app.py@@
```

`test_app.py`:

```python
@@file test_app.py@@
```

## Run it
```bash
python -m pip install pytest
python -m pytest -q
```

Both tests pass.

## If it breaks
- **`No module named pytest`.** Install it in the active environment.
- **No tests found.** File and function names start with `test_`.
- **`ModuleNotFoundError: app`.** Run from the folder that has `app.py`.

## Exercise
Test that a 51-character title is refused.

<details markdown="1">
<summary>Show a solution</summary>

```python
def test_refuses_a_long_title():
    assert client.post("/tasks", json_data={"title": "x" * 51}).status_code == 422
```

</details>

## Recap
Test what should work and what should be refused.
