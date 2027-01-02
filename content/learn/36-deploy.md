# Lesson 36: Deploy

## What you will build
Your project started the way a server runs it.

## New words
- **Production**: the copy real people use.
- **Environment variable**: a setting given to a program from outside.

## Code
No new code. On your server set:

```text
FLAXON_DEBUG=false
FLAXON_SECRET_KEY=your-long-random-value
FLAXON_ALLOWED_HOSTS=your-domain.example
```

## Run it
```bash
python -m pip install -r requirements.txt
python management.py migrate
python management.py build
flaxon run app:app --host 0.0.0.0 --port 8000
```

`build` compiles the Teloce pages. Put a proxy or your host's HTTPS in front.

The database and Admin data are files in `data/`, so your host must **keep that folder** between deploys, or use a database server through `DATABASE_URL`. Serverless hosts that discard files are a poor fit for the default setup.

## If it breaks
- **`400 Bad Request`.** Add the domain to `FLAXON_ALLOWED_HOSTS`.
- **Starts, then cannot save.** The folder is read-only or temporary.
- **Missing secret.** Set the variable on the server.

## Exercise
Start with a wrong host name in the request and see what happens.

<details markdown="1">
<summary>Show a solution</summary>

`curl -H "Host: evil.example" http://127.0.0.1:8000/` returns `400`.

</details>

## Recap
Set the variables, migrate, build, run. The login limiter and task queue here suit one process only. See [deployment](../deployment.html).
