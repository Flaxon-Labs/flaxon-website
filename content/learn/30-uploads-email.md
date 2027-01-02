# Lesson 30: File uploads and email

## What you will build
An upload that accepts a small text file and reports it by email.

## New words
- **Multipart**: how browsers send files.
- **Adapter**: the part that delivers email. The console one only prints.

## Code
`app.py`:

```python
@@file app.py@@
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
@@file output.txt@@
```

## If it breaks
- **`Too many uploaded files` with one file.** In Flaxon 0.4.0, `max_files=1` refuses one file. Use `2` and check the count yourself.
- **`400` about Content-Type.** Send a form upload, not JSON.
- **No real email arrives.** The console adapter does not send any.

## Exercise
Also accept `.md` files, and keep `.txt` for the saved name.

<details markdown="1">
<summary>Show a solution</summary>

Use `endswith((".txt", ".md"))`.

</details>

## Recap
Limit size and type, choose the file name yourself, and keep uploads out of public folders. The extension does not prove what is inside a file. This route has no login: add one before publishing.
