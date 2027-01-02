from flaxon.testing import TestClient

from app import app

client = TestClient(app)


def test_creates_a_task():
    response = client.post("/tasks", json_data={"title": "Buy milk"})
    assert response.status_code == 201
    assert response.json() == {"title": "Buy milk"}


def test_refuses_an_empty_title():
    assert client.post("/tasks", json_data={"title": ""}).status_code == 422
