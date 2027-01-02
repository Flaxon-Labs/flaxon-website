import uuid

from flaxon import Flaxon, JSONResponse, Request
from flaxon.exceptions import BadRequest
from flaxon.files.storage import FileStorage
from flaxon.files.upload import FileUpload
from flaxon.mail.adapters.console import ConsoleAdapter
from flaxon.mail.mailer import Mailer
from flaxon.mail.message import Email

app = Flaxon("tasks")
# 1 MB. max_files is 2 because Flaxon 0.4.0 refuses exactly max_files files.
uploads = FileUpload(max_size=1024 * 1024, max_files=2)
storage = FileStorage("uploads")
mailer = Mailer(ConsoleAdapter())  # prints the email instead of sending it


@app.post("/upload")
async def upload(request: Request):
    files = await uploads.parse(request)
    if len(files) != 1 or not files[0].filename.lower().endswith(".txt"):
        raise BadRequest("Send one .txt file.")
    data = await files[0].read()
    if len(data) > uploads.max_size:
        raise BadRequest("The file is too large.")
    name = f"{uuid.uuid4().hex}.txt"  # never use the visitor's file name as a path
    storage.save_bytes(data, name)
    await mailer.send(
        Email(to=["you@example.com"], from_address="app@example.com", subject="New file", body=name)
    )
    return JSONResponse({"size": len(data)}, status_code=201)
