# Lesson 17: Forms

## What you will build
A form that adds a task.

## New words
- **Form**: HTML that sends what you typed.
- **Redirect**: a reply that sends the browser to another address. It stops a refresh from sending the form twice.

## Code
Keep the `pages` folder. Add the form to the end of `templates/tasks.html`:

```html
@@file templates/tasks.html@@
```

Replace `app.py`:

```python
@@file app.py@@
```

## Run it
```bash
flaxon run app:app --reload
```

Type a task and click **Add**. Behind the scenes:

```text
@@file output.txt@@
```

Tasks live in memory, so they disappear when the server restarts.

**Do not publish this yet.** The form has no login and no protection against forged submissions (CSRF).

## If it breaks
- **`405`.** The form's `action` must match the `POST` route.
- **Nothing is added.** The input needs `name="title"`.
- **An error mentioning multipart.** Install with `"flaxon[standard]"`.

## Exercise
Ignore a task that is already in the list.

<details markdown="1">
<summary>Show a solution</summary>

```python
if title and title not in TASKS:
    TASKS.append(title[:50])
```

</details>

## Recap
A form sends data with `POST`, your route reads it and redirects. Next, lessons 18 onwards are not written yet: see the [full-stack course](../fullstack/index.html).
