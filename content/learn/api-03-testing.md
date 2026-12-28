# Backend only: test your API

A test is code that checks your code. Create `tests/test_tasks.py`:

```python
@@file test_tasks.py@@
```

Run it:

```bash
python -m pytest
```

Every test should pass. The starter's `tests/conftest.py` points tests at a temporary database, so your own data is safe.

**If it breaks:** `ModuleNotFoundError: pytest` means you have not installed `requirements-dev.txt`. A `404` in the test means the module is not mounted.

Next: [run it in production](api-04-run.html).
