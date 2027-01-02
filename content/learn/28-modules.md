# Lesson 28: Modules

## What you will build
A feature kept in its own file.

## New words
- **Module**: a group of routes that you attach to the app.
- **Prefix**: the start of the address for every route in it.

## Code
`notes.py`:

```python
@@file notes.py@@
```

`app.py`:

```python
@@file app.py@@
```

## Run it
Make a new folder `modules-demo` for this lesson. From inside it:

```bash
flaxon run app:app --reload
```

A script that calls it gets:

```text
@@file output.txt@@
```

## If it breaks
- **`404`.** Check the prefix and the trailing slash.
- **`ImportError`.** The two files must be in the same folder.
- **Routes missing.** You forgot `mount_module`.

## Exercise
Add a `/count` route to the module.

<details markdown="1">
<summary>Show a solution</summary>

```python
@notes.get("/count")
async def count():
    return {"count": 1}
```

</details>

## Recap
One folder or file per feature, mounted once.
