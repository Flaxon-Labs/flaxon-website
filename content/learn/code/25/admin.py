"""Only explicitly registered models appear in Admin."""

from models import Project, ProjectNote, Task


def register(admin):
    admin.register(
        ProjectNote,
        list_display=["id", "title", "created_at"],
        search_fields=["title", "body"],
        ordering=["-created_at"],
    )
    admin.register(Project, list_display=["id", "name"], search_fields=["name"])
    admin.register(
        Task,
        list_display=["id", "title", "done"],
        search_fields=["title"],
        list_filter=["done"],
        ordering=["-id"],
    )
