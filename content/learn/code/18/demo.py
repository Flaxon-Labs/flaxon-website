from flaxon.testing import TestClient

from app import app

print("GET / ->", TestClient(app).get("/").status_code)
