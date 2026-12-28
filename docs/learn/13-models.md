# Lesson 13: Database tables and migrations

## What you will build

A table that stores tasks.

## New words

* **Model**: a Python class that describes a table.
* **Migration**: a file that records a change to the tables.

## Code

Add this to the **end** of `models.py`:

```python
class Task(Model):
    id = fields.IntField(primary_key=True)
    title = fields.CharField(max_length=200)
    done = fields.BooleanField(default=False)

    class Meta:
        table = "tasks"
```

## Run it

```bash
python management.py makemigrations
python management.py migrate
```

`makemigrations` writes a file in `migrations/`. `migrate` applies it. The last lines should report `OK`.

## If it breaks

* **`No changes detected`.** Save `models.py`, and check the class is not indented.
* **`no such table: tasks`.** Run `migrate`.
* **A field cannot be added to existing rows.** Give it a `default` or `null=True`.

## Exercise

Add a `notes` text field with an empty default, then migrate again.

Show a solution

```python
notes = fields.TextField(default="")
```

## Recap

Change a model, then `makemigrations`, then `migrate`.

Mark as done [All lessons](index.html)

[Download this lesson's code](../../downloads/learn/lesson-13.zip)
