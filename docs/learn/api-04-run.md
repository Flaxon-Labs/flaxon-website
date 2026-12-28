# Backend only: run it for real

Before others use your API:

1. Set `FLAXON_DEBUG=false`.
2. Set `FLAXON_SECRET_KEY` to a long random value: `python -c "import secrets; print(secrets.token_urlsafe(48))"`.
3. Set `FLAXON_ALLOWED_HOSTS` to your domain.
4. Use a database that is kept between restarts, and run `python management.py migrate`.
5. Start without `--reload`: `flaxon run app:app --host 0.0.0.0 --port 8000`.

The task routes in this course have **no login**. Add authentication and ownership checks before publishing them.

Next: read [deployment](../deployment.html) and [authentication](../guides/authentication.html).

Mark as done [All lessons](index.html)
