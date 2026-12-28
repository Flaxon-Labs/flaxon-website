# Backend only: test your API

A test is code that checks your code. Create `tests/test_tasks.py`:

```python
import httpx
import pytest

from app import create_app

@pytest.fixture
async def app():
    application = create_app()
    await application.lifecycle.startup()
    with application.db.bind():
        await application.db.context.generate_schemas()
        yield application
    await application.lifecycle.shutdown()

@pytest.mark.asyncio
async def test_create_and_list(app):
    transport = httpx.ASGITransport(app=app)
    async with httpx.AsyncClient(transport=transport, base_url="http://testserver") as client:
        created = await client.post("/api/tasks/", json={"title": "Buy milk"})
        assert created.status_code == 201
        items = (await client.get("/api/tasks/")).json()["items"]
        assert [item["title"] for item in items] == ["Buy milk"]
```

Run it:

```bash
python -m pytest
```

Every test should pass. The starter's `tests/conftest.py` points tests at a temporary database, so your own data is safe.

**If it breaks:** `ModuleNotFoundError: pytest` means you have not installed `requirements-dev.txt`. A `404` in the test means the module is not mounted.

Next: [run it in production](api-04-run.html).

Mark as done [All lessons](index.html)
