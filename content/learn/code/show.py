"""Helper for checking lessons: send requests and print what comes back."""

from flaxon.testing import TestClient


def client(app):
    test_client = TestClient(app)
    test_client._run(app.lifecycle.startup())  # connect the database, as the server does
    test_client.lesson_app = app
    return test_client


def show(test_client, method, path, data=None, status_only=False):
    options = {} if data is None else {"json_data": data}
    response = getattr(test_client, method.lower())(path, **options)
    print(method, path, "->", response.status_code, "" if status_only else response.text)


def done(test_client):
    test_client._run(test_client.lesson_app.lifecycle.shutdown())  # close the database so Python can exit
