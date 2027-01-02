# Lesson 23: Users see only their own data

## What you will build
Every project has an owner, and nobody else can touch it.

## New words
- **Authentication**: who are you?
- **Authorization**: are you allowed to do this?

## Code
In `models.py`, give `Project` an owner and `Task` a creation time:

```python
    # in Project
    owner = fields.ForeignKeyField("models.User", related_name="projects", on_delete=fields.CASCADE)

    # in Task
    created_at = fields.DatetimeField(auto_now_add=True)
```

Replace `modules/tasks/module.py`:

```python
@@file modules/tasks/module.py@@
```

## Run it
Old rows have no owner, so reset your practice database as in lesson 15 (delete `data/app.sqlite3` and the numbered migration files; this erases data). Then migrate and start the server.

A test with two users, Ana and Ben, gets:

```text
@@file output.txt@@
```

Ben gets `404`, not `403`, so he cannot even learn that the project exists.

## If it breaks
- **`no such column: owner_id`.** Reset and migrate again.
- **`401` everywhere.** Sign in first.
- **You see another user's data.** A query is missing its owner filter.

## Exercise
Add a route that renames one of your own projects.

<details markdown="1">
<summary>Show a solution</summary>

```python
@tasks.patch("/projects/<int:project_id>")
async def rename_project(request: Request, project_id: int, data: NewProject):
    check_source(request)
    project = await own_project(await require_user(request), project_id)
    project.name = data.name
    await project.save()
    return {"id": project.id, "name": project.name}
```

</details>

## Recap
Filter **every** query by the signed-in user, on the server. Never trust an owner id sent by the browser.
