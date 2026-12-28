# Lesson 6: Your first route

## What you will build
A web app with one page that answers with JSON.

## New words
- **App**: the object that receives requests.
- **Route**: the link between an address and a function.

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

Press `Ctrl+C` to stop the server.

## If it breaks
- **`Address already in use`.** Another server is running. Stop it, or add `--port 8001`.
- **`404 Not found`.** No route matches that address.
- **`Could not import module "app"`.** Run the command in the folder that contains `app.py`.

## Exercise
Add an `/about` route that returns your name.

<details markdown="1">
<summary>Show a solution</summary>

```python
@app.get("/about")
async def about():
    return {"name": "Ana"}
```

</details>

## Recap
Return a dictionary and Flaxon sends it as JSON.
