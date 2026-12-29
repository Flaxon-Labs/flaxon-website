from flaxon.testing import TestClient

from app import app

response = TestClient(app).get("/")
print("GET / ->", response.status_code)
for line in response.text.splitlines():
    if "<h1>" in line or "<li>" in line:
        print("GET / ->", line.strip())
