# Lesson 24: Set up Admin

## What you will build
A staff dashboard with its own login.

## New words
- **Admin**: pages for staff to manage data.
- **Staff account**: separate from the users of lesson 22.

## Code
No new code. The starter already turns Admin on.

## Run it
```bash
python management.py setup-admin
python management.py runserver
```

Type a username, a strong password (twice) and an email. Then open `http://127.0.0.1:8000/admin/login` and sign in.

## If it breaks
- **Password refused.** Use a longer one with letters, numbers and symbols.
- **Cannot sign in.** Use the staff account, not an app user.
- **`401` at `/admin`.** Go to `/admin/login`.

## Exercise
Find the **Users** and **Roles** pages.

<details markdown="1">
<summary>Show a solution</summary>

They are in the left menu, and they manage staff, not your app's users.

</details>

## Recap
Admin can see all data, so give accounts only to people you trust.
