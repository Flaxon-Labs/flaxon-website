import asyncio

import uvicorn
import websockets

from app import app


async def main():
    server = uvicorn.Server(uvicorn.Config(app, port=8765, log_level="critical"))
    job = asyncio.create_task(server.serve())
    while not server.started:
        await asyncio.sleep(0.05)
    async with websockets.connect("ws://127.0.0.1:8765/ws") as ana:
        async with websockets.connect("ws://127.0.0.1:8765/ws") as ben:
            await asyncio.sleep(0.2)
            await ana.send("Buy milk")
            print("ana receives ->", await asyncio.wait_for(ana.recv(), 5))
            print("ben receives ->", await asyncio.wait_for(ben.recv(), 5))
    server.should_exit = True
    await job


asyncio.run(main())
