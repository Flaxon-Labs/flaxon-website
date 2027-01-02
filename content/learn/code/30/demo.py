from flaxon.testing import TestClient

from app import app

client = TestClient(app)


def upload(filename):
    body = (
        "--x\r\n"
        f'Content-Disposition: form-data; name="file"; filename="{filename}"\r\n'
        "Content-Type: text/plain\r\n\r\n"
        "hello\r\n"
        "--x--\r\n"
    ).encode()
    headers = {"content-type": "multipart/form-data; boundary=x"}
    response = client.post("/upload", content=body, headers=headers)
    print("POST /upload", filename, "->", response.status_code, response.text if response.status_code == 201 else "")


upload("notes.txt")
upload("virus.exe")
