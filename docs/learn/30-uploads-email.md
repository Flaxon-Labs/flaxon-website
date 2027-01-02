# Lesson 30: File uploads and email

## What you will build

An upload that accepts a small text file and reports it by email.

## New words

* **Multipart**: how browsers send files.
* **Adapter**: the part that delivers email. The console one only prints.

## Code

`app.py`:

```python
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
```

## Run it

Make a new folder `upload-demo` for this lesson. From inside it:

```bash
flaxon run app:app --reload
```

Send a file with:

```bash
curl -F "file=@notes.txt" http://127.0.0.1:8000/upload
```

On Windows PowerShell type `curl.exe`. A script that calls it gets:

```text
POST /upload notes.txt -> 201 {"size":5}
POST /upload virus.exe -> 400
```

## If it breaks

* **`Too many uploaded files` with one file.** In Flaxon 0.4.0, `max_files=1` refuses one file. Use `2` and check the count yourself.
* **`400` about Content-Type.** Send a form upload, not JSON.
* **No real email arrives.** The console adapter does not send any.

## Exercise

Also accept `.md` files, and keep `.txt` for the saved name.

Show a solution

Use `endswith((".txt", ".md"))`.

## Recap

Limit size and type, choose the file name yourself, and keep uploads out of public folders. The extension does not prove what is inside a file. This route has no login: add one before publishing.

Mark as done [All lessons](index.html)

[Download this lesson's code](../../downloads/learn/lesson-30.zip)
