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
