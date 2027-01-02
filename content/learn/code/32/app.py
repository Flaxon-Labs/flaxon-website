from flaxon import Flaxon

app = Flaxon("tasks")
clients = set()


@app.websocket("/ws")
async def updates(socket):
    await socket.accept()
    clients.add(socket)
    try:
        while True:
            text = await socket.receive_text()
            for other in list(clients):
                await other.send_json({"task": text[:200]})
    finally:
        clients.discard(socket)
