# Lesson 27: CMS basics

## What you will build
An **Announcements** content type that editors manage.

## New words
- **CMS**: tools for editing content, with drafts and publishing.
- **Content type**: the shape of one kind of content.

## Code
Create `content.py`:

```python
@@file content.py@@
```

In `app.py`, add `from content import register_content`, and under `dashboard = configure_admin(app)` add:

```python
    register_content(app)
```

## Run it
Restart and open `http://127.0.0.1:8000/admin/cms`. Choose **Announcements** and create one.

## If it breaks
- **`'Flaxon' object has no attribute 'cms'`.** The call must come **after** `configure_admin(app)`.
- **CMS is missing.** Check `CMS_ENABLED = True` in `settings.py`.
- **Visitors cannot see it.** Creating content does not add a public page.

## Exercise
Add an optional `summary` field.

<details markdown="1">
<summary>Show a solution</summary>

```python
CMSField("summary", type="textarea")
```

</details>

## Recap
You describe content and Admin builds the editor. Next, [lesson 28](28-modules.html).
