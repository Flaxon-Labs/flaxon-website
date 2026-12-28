# Lesson 10: Try your API at /docs

## What you will build
A page that lists your routes and lets you send requests.

## New words
- **API**: the addresses a program can call.
- **OpenAPI**: a standard description of an API. `/docs` is drawn from it.

## Code
`app.py`:

```python
@@file app.py@@
```

Only `openapi=True` is new.

## Run it
Start the server from the folder that holds `app.py`:

```bash
flaxon run app:app --reload
```

Open these addresses at `http://127.0.0.1:8000`. The status code and reply should match:

```text
@@file output.txt@@
```

Then open `http://127.0.0.1:8000/docs`. Click **POST /tasks**, **Try it out**, type a title and click **Execute**.

![The /docs page listing the routes](../../assets/images/learn/docs-page.png)

## If it breaks
- **`/docs` shows 404.** Check that the app has `openapi=True`.
- **The page is blank.** Reload, and look at the terminal for errors.
- **Your new route is missing.** Save the file. `--reload` restarts the server.

## Exercise
Add a `GET /tasks` route and find it on `/docs`.

<details markdown="1">
<summary>Show a solution</summary>

```python
@app.get("/tasks")
async def list_tasks():
    return {"items": []}
```

</details>

## Recap
`/docs` is the quickest way to try your app.
