import asyncio
import signal

from flaxon import Flaxon, JSONResponse
from flaxon.tasks import Scheduler, Task, TaskQueue, TaskRegistry, Worker

app = Flaxon("tasks")
queue = TaskQueue()
registry = TaskRegistry()
worker = Worker(registry, queue=queue, concurrency=1)
scheduler = Scheduler(queue)
done: list[str] = []


async def remind(text):
    done.append(text)


# The worker only runs names it knows. Unknown names fail without any message.
for name in ("heartbeat", "reminder"):
    registry.register(name, remind)


async def start_background():
    # Flaxon 0.4.0's worker takes over Ctrl+C from the web server. Give it back.
    saved = {name: signal.getsignal(name) for name in (signal.SIGINT, signal.SIGTERM)}
    app.worker_job = asyncio.create_task(worker.start())
    await asyncio.sleep(0)  # let the worker start
    for name, handler in saved.items():
        if hasattr(signal, "SIGHUP"):  # not Windows
            asyncio.get_running_loop().remove_signal_handler(name)
        signal.signal(name, handler)
    scheduler.schedule(Task("heartbeat", remind, args=("heartbeat",)), interval=3600)
    await scheduler.start()


async def stop_background():
    await scheduler.stop()
    await worker.stop()
    await app.worker_job


app.lifecycle.on_startup(start_background)
app.lifecycle.on_shutdown(stop_background)


@app.post("/remind")
async def add_reminder():
    await queue.push(Task("reminder", remind, args=("reminder",)))
    return JSONResponse({"queued": True}, status_code=202)


@app.get("/done")
async def finished():
    return {"items": done}
