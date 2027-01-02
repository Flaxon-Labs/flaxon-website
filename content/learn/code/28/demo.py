from flaxon.testing import TestClient

from app import app

client = TestClient(app)

for path in ("/api/notes/", "/notes/"):
    print("GET", path, "->", client.get(path).status_code)
