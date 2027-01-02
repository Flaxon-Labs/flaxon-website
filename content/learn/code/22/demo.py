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
call("GET", "/api/auth/me")
call("GET", "/api/auth/me", cookie=ana)
call("POST", "/api/auth/login", {"email": "ana@example.com", "password": "wrong password here"})
call("POST", "/api/auth/login", {"email": "ana@example.com", "password": PASSWORD},
     headers={**JSON, "origin": "https://evil.example"})
call("POST", "/api/auth/logout", cookie=ana)
call("GET", "/api/auth/me", cookie=ana)
done(c)
