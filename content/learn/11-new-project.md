# Lesson 11: Create a real project

## What you will build
A complete project with a welcome page, a database and Admin.

## New words
- **Starter**: a ready-made project that Flaxon writes for you.
- **Module**: a folder for one feature.

## Code
Want only an API, like Flask or FastAPI? Follow the [backend-only path](api-01-choose.html) instead.

Leave the small app behind and run, from `flaxon-course`, with `.venv` active:

```bash
flaxon new tasks --no-venv
cd tasks
python -m pip install -r requirements.txt
```

| File | What it is for |
|---|---|
| `app.py` | builds the app and connects modules |
| `settings.py` | configuration |
| `models.py` | your database tables |
| `modules/` | one folder per feature |
| `management.py` | commands such as `migrate` |
| `admin.py` | which tables staff can edit |

## Run it
```bash
python management.py check
python management.py migrate
python management.py runserver
```

Open `http://127.0.0.1:8000`. You should see the welcome page.

![The welcome page of a new Flaxon project](../../assets/images/learn/welcome.png)

## If it breaks
- **`Studio is not installed`.** Run `python -m pip install -r requirements.txt` in the active environment.
- **`No module named settings`.** Run commands inside the `tasks` folder.
- **The page will not load.** Check that the server is still running.

## Exercise
Run `flaxon welcome` inside the project.

<details markdown="1">
<summary>Show a solution</summary>

```bash
flaxon welcome
```

</details>

## Recap
`flaxon new` gives you the whole structure. You add features to it.
