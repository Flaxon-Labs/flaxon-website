from flaxon.testing import TestClient

from app import app

client = TestClient(app)
import asyncio

client._run(app.lifecycle.startup())
print("POST /remind ->", client.post("/remind").status_code)
client._run(asyncio.sleep(2))
print("GET /done ->", sorted(client.get("/done").json()["items"]))
client._run(app.lifecycle.shutdown())
