from show import client, done
from app import app

c = client(app)
JSON = {"content-type": "application/json"}
PASSWORD = "correct-horse-battery"


def call(method, path, data=None, cookie="", label="", headers=None):
    options = {"headers": {**(JSON if headers is None else headers), "cookie": cookie}}
    if data is not None:
        options["json_data"] = data
    response = getattr(c, method.lower())(path, **options)
    print(label + method, path, "->", response.status_code)
    return response


def sign_up(email):
    response = call("POST", "/api/auth/register", {"email": email, "password": PASSWORD})
    return response.headers["set-cookie"].split(";")[0]


ana = sign_up("ana@example.com")
ben = sign_up("ben@example.com")
call("POST", "/api/tasks/projects", {"name": "Home"}, ana, "ana: ")
call("POST", "/api/tasks/projects/1", {"title": "Buy milk"}, ana, "ana: ")
call("GET", "/api/tasks/projects/1", cookie=ana, label="ana: ")
call("GET", "/api/tasks/projects/1", cookie=ben, label="ben: ")
call("POST", "/api/tasks/projects/1", {"title": "Sneaky"}, ben, "ben: ")
call("PATCH", "/api/tasks/1", {"done": True}, ben, "ben: ")
call("DELETE", "/api/tasks/1", cookie=ben, label="ben: ")
call("GET", "/api/tasks/projects")
assert c.get("/api/tasks/projects", headers={"cookie": ben}).json() == {"items": []}
items = c.get("/api/tasks/projects/1", headers={"cookie": ana}).json()["items"]
assert [(i["title"], i["done"]) for i in items] == [("Buy milk", False)], items
done(c)
