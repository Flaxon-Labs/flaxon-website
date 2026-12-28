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
