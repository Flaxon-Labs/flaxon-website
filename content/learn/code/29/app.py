import time

from flaxon import Flaxon
from flaxon.exceptions import BadRequest

app = Flaxon("tasks")


class Timing:
    """Runs around every request and adds a response header."""

    def __init__(self, app):
        self.app = app

    async def __call__(self, scope, receive, send):
        start = time.perf_counter()

        async def send_with_time(message):
            if message["type"] == "http.response.start":
                seconds = f"{time.perf_counter() - start:.4f}"
                message["headers"] = [*message.get("headers", []), (b"x-seconds", seconds.encode())]
            await send(message)

        await self.app(scope, receive, send_with_time if scope["type"] == "http" else send)


app.add_middleware(Timing)


@app.get("/divide/<int:number>")
async def divide(number: int):
    if number == 0:
        raise BadRequest("You cannot divide by zero.")
    return {"result": 100 / number}
