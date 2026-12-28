# Lesson 13: Database tables and migrations

## What you will build
A table that stores tasks.

## New words
- **Model**: a Python class that describes a table.
- **Migration**: a file that records a change to the tables.

## Code
Add this to the **end** of `models.py`:

```python
@@file models_task.py@@
```

## Run it
```bash
python management.py makemigrations
python management.py migrate
```

`makemigrations` writes a file in `migrations/`. `migrate` applies it. The last lines should report `OK`.

## If it breaks
- **`No changes detected`.** Save `models.py`, and check the class is not indented.
- **`no such table: tasks`.** Run `migrate`.
- **A field cannot be added to existing rows.** Give it a `default` or `null=True`.

## Exercise
Add a `notes` text field with an empty default, then migrate again.

<details markdown="1">
<summary>Show a solution</summary>

```python
notes = fields.TextField(default="")
```

</details>

## Recap
Change a model, then `makemigrations`, then `migrate`.
