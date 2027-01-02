from flaxon.modules import FlaxonModule

notes = FlaxonModule("notes")


@notes.get("/")
async def list_notes():
    return {"items": ["Buy milk"]}
