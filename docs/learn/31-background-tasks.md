# Lesson 31: Background tasks and scheduling

## What you will build

Work that runs after the reply is sent, and a repeating job.

## New words

* **Queue**: a waiting line of jobs.
* **Worker**: takes jobs from the queue and runs them.
* **Scheduler**: adds jobs at set times.

## Code

`app.py`:

```python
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
```

## Run it

Make a new folder `tasks-demo` for this lesson. From inside it:

```bash
flaxon run app:app --reload
```

This app has no `/docs` page, so send the `POST` with `curl -X POST http://127.0.0.1:8000/remind`, then open `/done`. A script that calls it gets:

```text
POST /remind -> 202
GET /done -> ['heartbeat', 'reminder']
```

## If it breaks

* **`Ctrl+C` does not stop the server.** In Flaxon 0.4.0 the worker takes over the signal. Keep the lines that give it back.
* **A job never runs, with no error.** Its name is not registered.
* **`@scheduled_task` does nothing.** In Flaxon 0.4.0 it only wraps the function. Use `Scheduler.schedule`.
* **Jobs lost after a restart.** This queue is in memory.

## Exercise

Run the heartbeat every 10 seconds.

Show a solution

Change `interval=3600` to `interval=10`.

## Recap

Register the name, push the job, let the worker run it. With several server processes, each has its own queue.

Mark as done [All lessons](index.html)

[Download this lesson's code](../../downloads/learn/lesson-31.zip)
