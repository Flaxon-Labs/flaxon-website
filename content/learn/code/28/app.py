from flaxon import Flaxon

from notes import notes

app = Flaxon("tasks")
app.mount_module(notes, prefix="/api/notes")
