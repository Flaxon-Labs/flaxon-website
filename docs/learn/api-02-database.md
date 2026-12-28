# Backend only: an API with a database

```bash
flaxon new tasks --template api-db --no-venv
cd tasks
python -m pip install -r requirements-dev.txt
```

Add the `Task` model from [lesson 13](13-models.html) to the end of `models.py`. Create `modules/tasks/` with an empty `__init__.py` and the `module.py` from [lesson 14](14-crud.html).

In `app.py` add the import, then mount the module under the line that mounts `notes`:

```python
from modules.tasks.module import tasks
```

```python
    app.mount_module(tasks, prefix="/api/tasks")
```

Then:

```bash
python management.py makemigrations
python management.py migrate
flaxon run app:app --reload
```

Open `http://127.0.0.1:8000/docs`. The task routes behave as shown in lesson 14.

Next: [test your API](api-03-testing.html).

Mark as done [All lessons](index.html)
