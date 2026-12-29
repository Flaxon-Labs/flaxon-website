from flaxon.testing import TestClient

from app import TASKS, app

client = TestClient(app)
response = client.post(
    "/add", content=b"title=Buy+milk", headers={"content-type": "application/x-www-form-urlencoded"}
)
print("POST /add ->", response.status_code)
print("tasks ->", TASKS)
