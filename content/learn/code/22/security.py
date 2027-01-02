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
