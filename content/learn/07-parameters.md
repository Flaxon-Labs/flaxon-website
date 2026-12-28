# Lesson 7: Parts of an address: parameters and query strings

## What you will build
Routes that read values from the address.

## New words
- **Path parameter**: a changing part of the address, such as the `7` in `/tasks/7`.
- **Query string**: extra values after `?`, such as `?name=Ana`.

## Code
`app.py`:

```python
@@file app.py@@
```

`<int:task_id>` accepts whole numbers only. `page: int = 1` reads `?page=` and uses `1` when it is missing.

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
- **`404` for `/tasks/abc`.** `<int:...>` matches numbers only.
- **`422` for `?page=two`.** `page` must be a number.
- **The function complains about an argument.** The name in `<...>` must match the argument name.

## Exercise
Add `/square/<int:n>` that returns `n` times `n`.

<details markdown="1">
<summary>Show a solution</summary>

```python
@app.get("/square/<int:n>")
async def square(n: int):
    return {"result": n * n}
```

</details>

## Recap
Path parameters identify one thing. Query strings adjust what you get.
