from flaxon.testing import TestClient

from app import app

client = TestClient(app)
for method, data in (("GET", None), ("POST", {"title": "Buy milk"}), ("POST", {"title": ""}), ("GET", None)):
    options = {} if data is None else {"json_data": data}
    response = getattr(client, method.lower())("/api/tasks", **options)
    body = response.text if method == "GET" else ""
    print(method, "/api/tasks ->", response.status_code, body)
