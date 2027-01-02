# Lesson 22: Sign up, log in, log out

## What you will build

Accounts for your users, with passwords stored safely.

## New words

* **Password hash**: a one-way scramble. You store it, never the password.
* **Session**: the server's note that a browser has signed in.
* **Cookie**: a small value the browser sends back with each request.
* **CSRF**: another website tricking your visitor's browser into sending a request.

## Code

Continue in the `tasks` project from lesson 15. Add to the end of `models.py`:

```python
class User(Model):
    id = fields.IntField(primary_key=True)
    email = fields.CharField(max_length=254, unique=True)
    password_hash = fields.TextField()

    class Meta:
        table = "users"

class Session(Model):
    token_hash = fields.CharField(primary_key=True, max_length=64)
    user = fields.ForeignKeyField("models.User", related_name="sessions", on_delete=fields.CASCADE)
    expires_at = fields.BigIntField()

    class Meta:
        table = "sessions"
```

Create `security.py` next to `app.py`:

```python
"""Login sessions. The browser holds a random token; the database holds only its hash."""

import hashlib
import secrets
import time
from urllib.parse import urlsplit

from flaxon import JSONResponse
from flaxon.exceptions import Forbidden, TooManyRequests, Unauthorized
from flaxon.http.cookies import Cookie

from models import Session

COOKIE = "session"
LIFETIME = 8 * 60 * 60
attempts: dict[str, list[float]] = {}

def digest(token):
    return hashlib.sha256(token.encode()).hexdigest()

def check_source(request):
    """Refuse requests that another website could make with your visitor's cookie (CSRF)."""
    origin = request.headers.get("origin")
    if origin and urlsplit(origin).netloc != request.headers.get("host"):
        raise Forbidden("This request came from another website.")
    if "application/json" not in request.headers.get("content-type", ""):
        raise Forbidden("Send JSON.")

def limit(key):
    """Allow 5 tries a minute. This counts in memory, so it suits one server process."""
    recent = [t for t in attempts.get(key, []) if t > time.time() - 60]
    if len(recent) >= 5:
        raise TooManyRequests("Too many tries. Wait a minute.")
    attempts[key] = [*recent, time.time()]

def cookie_response(request, body, token, max_age, status=200):
    response = JSONResponse(body, status_code=status)
    cookie = Cookie(
        COOKIE, token, path="/", httponly=True, samesite="Lax", secure=not request.app.debug, max_age=max_age
    )
    response.headers.add("set-cookie", cookie.to_header())
    return response

async def start_session(request, user, status=200):
    token = secrets.token_urlsafe(32)
    await Session.create(token_hash=digest(token), user=user, expires_at=int(time.time()) + LIFETIME)
    return cookie_response(request, {"email": user.email}, token, LIFETIME, status)

async def end_session(request):
    await Session.filter(token_hash=digest(request.cookies.get(COOKIE, ""))).delete()
    return cookie_response(request, {"signed_out": True}, "", 0)

async def require_user(request):
    token = request.cookies.get(COOKIE, "")
    session = await Session.filter(token_hash=digest(token), expires_at__gt=int(time.time())).first()
    if not token or session is None:
        raise Unauthorized("Please sign in.")
    return await session.user
```

Create `modules/auth/` with an empty `__init__.py` and `module.py`:

```python
import asyncio

from flaxon import Request
from flaxon.exceptions import Conflict, Unauthorized
from flaxon.modules import FlaxonModule
from flaxon.security.password import PasswordHasher
from flaxon.validation import Schema, StrField

from models import User
from security import check_source, end_session, limit, require_user, start_session

auth = FlaxonModule("auth")
hasher = PasswordHasher()
# Checked when the email is unknown, so both cases take about as long.
DUMMY_HASH = hasher.hash("not a real password")

class Credentials(Schema):
    email = StrField(required=True, min_length=3, max_length=254)
    password = StrField(required=True, min_length=12, max_length=128)

@auth.post("/register")
async def register(request: Request, data: Credentials):
    check_source(request)
    email = data.email.strip().lower()
    limit(f"register:{email}")
    if await User.filter(email=email).exists():
        raise Conflict("Unable to create this account.")
    password_hash = await asyncio.to_thread(hasher.hash, data.password)
    user = await User.create(email=email, password_hash=password_hash)
    return await start_session(request, user, status=201)

@auth.post("/login")
async def login(request: Request, data: Credentials):
    check_source(request)
    email = data.email.strip().lower()
    limit(f"login:{email}")
    user = await User.filter(email=email).first()
    stored = user.password_hash if user else DUMMY_HASH
    correct = await asyncio.to_thread(hasher.verify, data.password, stored)
    if user is None or not correct:
        raise Unauthorized("Email or password is incorrect.")
    return await start_session(request, user)

@auth.post("/logout")
async def logout(request: Request):
    check_source(request)
    return await end_session(request)

@auth.get("/me")
async def me(request: Request):
    user = await require_user(request)
    return {"email": user.email}
```

In `app.py`, add `from modules.auth.module import auth`, and in `create_app()` add `app.mount_module(auth, prefix="/api/auth")`.

## Run it

```bash
python management.py makemigrations
python management.py migrate
python management.py runserver
```

In `/docs`, register with an email and a password of 12 characters or more, then call `/api/auth/me`. Your browser keeps the cookie. A script that tries each case gets:

```text
POST /api/auth/register -> 201
GET /api/auth/me -> 401
GET /api/auth/me -> 200
POST /api/auth/login -> 401
POST /api/auth/login -> 403
POST /api/auth/logout -> 200
GET /api/auth/me -> 401
```

## If it breaks

* **`401` on `/me`.** You have not signed in, or you logged out.
* **`429`.** Five tries a minute. Wait.
* **Cookie not kept on a real site.** With debug off the cookie needs HTTPS.

## Exercise

Why does a wrong email give the same message as a wrong password?

Show a solution

So a stranger cannot use the login form to find out who has an account. (The register form still reveals it. Confirming accounts by email would close that.)

## Recap

Passwords are hashed, the cookie is `HttpOnly`, and changes are refused from other websites. This is a learning version: before real users, add email verification, password reset and a shared rate limiter. Next, [lesson 23](23-permissions.html): signing in does not yet protect anyone's tasks.

Mark as done [All lessons](index.html)

[Download this lesson's code](../../downloads/learn/lesson-22.zip)
