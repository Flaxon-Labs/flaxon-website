# Lesson 35: Security checklist

## What you will build
A check of your project before anyone else uses it.

## New words
- **Attack surface**: everything a stranger can send to your app.

## Code
No new code. To turn off the public `/docs` page in a project from `flaxon new`, change one line in `app.py`:

```python
    app = Flaxon.from_settings(openapi=False)
```

## Run it
Go through each item:

- [ ] `FLAXON_DEBUG=false`.
- [ ] A long random `FLAXON_SECRET_KEY`, and `.env` not in Git.
- [ ] `FLAXON_ALLOWED_HOSTS` holds only your domain.
- [ ] Every private route calls `require_user` and filters by owner.
- [ ] Every route that changes data checks where the request came from.
- [ ] Uploads are limited, renamed and not public.
- [ ] HTTPS is on.
- [ ] Data Studio is off, and Admin accounts are few with strong passwords.
- [ ] You decided whether `/docs` should be public.
- [ ] Backups exist and you have restored one.

## If it breaks
- **`400` on every request.** Your domain is missing from the allowed hosts.
- **Login stops working.** Secure cookies need HTTPS.
- **`/docs` still shows.** Restart after editing.

## Exercise
Sign in as a second user and try to open the first user's project by its id.

<details markdown="1">
<summary>Show a solution</summary>

You should get `404`, as in lesson 23.

</details>

## Recap
A checklist does not prove an app is safe. Get a review before storing sensitive data.
