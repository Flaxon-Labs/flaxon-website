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
