# Lesson 22: Sign up, log in, log out

## What you will build
Accounts for your users, with passwords stored safely.

## New words
- **Password hash**: a one-way scramble. You store it, never the password.
- **Session**: the server's note that a browser has signed in.
- **Cookie**: a small value the browser sends back with each request.
- **CSRF**: another website tricking your visitor's browser into sending a request.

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
@@file security.py@@
```

Create `modules/auth/` with an empty `__init__.py` and `module.py`:

```python
@@file modules/auth/module.py@@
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
@@file output.txt@@
```

## If it breaks
- **`401` on `/me`.** You have not signed in, or you logged out.
- **`429`.** Five tries a minute. Wait.
- **Cookie not kept on a real site.** With debug off the cookie needs HTTPS.

## Exercise
Why does a wrong email give the same message as a wrong password?

<details markdown="1">
<summary>Show a solution</summary>

So a stranger cannot use the login form to find out who has an account. (The register form still reveals it. Confirming accounts by email would close that.)

</details>

## Recap
Passwords are hashed, the cookie is `HttpOnly`, and changes are refused from other websites. This is a learning version: before real users, add email verification, password reset and a shared rate limiter. Next, [lesson 23](23-permissions.html): signing in does not yet protect anyone's tasks.
