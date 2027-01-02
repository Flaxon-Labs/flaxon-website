# Lesson 27: CMS basics

## What you will build

An **Announcements** content type that editors manage.

## New words

* **CMS**: tools for editing content, with drafts and publishing.
* **Content type**: the shape of one kind of content.

## Code

Create `content.py`:

```python
from flaxon.admin.cms import CMSField, ContentType

def register_content(app):
    app.cms.register(
        ContentType(
            name="announcement",
            label="Announcement",
            label_plural="Announcements",
            fields=[CMSField("title", required=True), CMSField("body", type="richtext")],
            list_display=["title", "status", "updated_at"],
        )
    )
```

In `app.py`, add `from content import register_content`, and under `dashboard = configure_admin(app)` add:

```python
    register_content(app)
```

## Run it

Restart and open `http://127.0.0.1:8000/admin/cms`. Choose **Announcements** and create one.

## If it breaks

* **`'Flaxon' object has no attribute 'cms'`.** The call must come **after** `configure_admin(app)`.
* **CMS is missing.** Check `CMS_ENABLED = True` in `settings.py`.
* **Visitors cannot see it.** Creating content does not add a public page.

## Exercise

Add an optional `summary` field.

Show a solution

```python
CMSField("summary", type="textarea")
```

## Recap

You describe content and Admin builds the editor. Next, [lesson 28](28-modules.html).

Mark as done [All lessons](index.html)

[Download this lesson's code](../../downloads/learn/lesson-27.zip)
