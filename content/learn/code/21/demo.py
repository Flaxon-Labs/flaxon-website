from flaxon.testing import TestClient

from app import app

client = TestClient(app)
for path in ("/", "/about", "/nope"):
    print("GET", path, "->", client.get(path).status_code)
