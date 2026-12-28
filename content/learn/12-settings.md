# Lesson 12: Settings and .env

## What you will build
Your project's name read from settings, and secrets kept out of code.

## New words
- **Setting**: a value that configures the app.
- **.env**: a private file of settings for your computer. Never commit it.

## Code
Open `settings.py`. Change the project name:

```python
PROJECT_NAME = "My Tasks"
```

Secrets such as `FLAXON_SECRET_KEY` belong in `.env`, which the starter lists in `.gitignore`. If you have no `.env` file yet, copy `.env.example` to `.env`. Read your own values like this:

```python
ITEMS_PER_PAGE = env.int("ITEMS_PER_PAGE", default=20)
```

## Run it
```bash
python management.py runserver
```

The welcome page now shows **My Tasks**.

## If it breaks
- **`FLAXON_SECRET_KEY` is missing.** The `.env` file is gone. Copy `.env.example` to `.env` and set a long random value.
- **A change has no effect.** Stop the server and start it again.
- **`.env` shows up in `git status`.** Add `.env` to `.gitignore` before committing.

## Exercise
Add an `ITEMS_PER_PAGE=5` line to `.env`.

<details markdown="1">
<summary>Show a solution</summary>

```text
ITEMS_PER_PAGE=5
```

</details>

## Recap
Code is shared. Secrets stay in `.env`.
