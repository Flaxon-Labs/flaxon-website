from flaxon.testing import TestClient

from app import app

client = TestClient(app)

for path in ("/divide/4", "/divide/0"):
    response = client.get(path)
    print("GET", path, "->", response.status_code, "timed:", "x-seconds" in response.headers)
