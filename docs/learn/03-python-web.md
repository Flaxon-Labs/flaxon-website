# Lesson 3: Python you need: imports, type hints, async and decorators

## What you will build

The four Python features you will see in every Flaxon file.

## New words

* **Import**: use code from another module.
* **Type hint**: a note saying what kind of value is expected, such as `n: int`.
* **async / await**: lets Python do other work while it waits.
* **Decorator**: an `@something` line that adds behaviour to the function below it.

## Code

Create `web_python.py`:

```python
import asyncio

routes = {}

def get(path):
    def remember(function):
        routes[path] = function
        return function

    return remember

@get("/")
async def home() -> str:
    await asyncio.sleep(0.1)
    return "Welcome"

async def main():
    print(await routes["/"]())

asyncio.run(main())
```

In Flaxon, `@app.get("/")` is a decorator. It means: *when someone visits `/`, run this function*.

## Run it

In your terminal:

```bash
python web_python.py
```

You should see:

```text
Welcome
```

## If it breaks

* **`RuntimeWarning: coroutine ... was never awaited`.** You called an `async` function without `await`.
* **`SyntaxError: 'await' outside function`.** `await` only works inside an `async def`.
* **`ModuleNotFoundError`.** Check the spelling of the import.

## Exercise

Write an `async` function `double(n: int)` and print `double(4)`.

Show a solution

```python
async def double(n: int) -> int:
    return n * 2

# inside main():
print(await double(4))
```

## Recap

You can read an import, a type hint, `async`/`await` and a decorator.

Mark as done [All lessons](index.html)

[Download this lesson's code](../../downloads/learn/lesson-03.zip)
