# Lesson 31: Background tasks and scheduling

## What you will build
Work that runs after the reply is sent, and a repeating job.

## New words
- **Queue**: a waiting line of jobs.
- **Worker**: takes jobs from the queue and runs them.
- **Scheduler**: adds jobs at set times.

## Code
`app.py`:

```python
@@file app.py@@
```

## Run it
Make a new folder `tasks-demo` for this lesson. From inside it:

```bash
flaxon run app:app --reload
```

This app has no `/docs` page, so send the `POST` with `curl -X POST http://127.0.0.1:8000/remind`, then open `/done`. A script that calls it gets:

```text
@@file output.txt@@
```

## If it breaks
- **`Ctrl+C` does not stop the server.** In Flaxon 0.4.0 the worker takes over the signal. Keep the lines that give it back.
- **A job never runs, with no error.** Its name is not registered.
- **`@scheduled_task` does nothing.** In Flaxon 0.4.0 it only wraps the function. Use `Scheduler.schedule`.
- **Jobs lost after a restart.** This queue is in memory.

## Exercise
Run the heartbeat every 10 seconds.

<details markdown="1">
<summary>Show a solution</summary>

Change `interval=3600` to `interval=10`.

</details>

## Recap
Register the name, push the job, let the worker run it. With several server processes, each has its own queue.
