# Lesson 2: Python you need: values, functions and classes

## What you will build

A tiny task list in plain Python.

## New words

* **Variable**: a name for a value.
* **Dictionary**: pairs of keys and values, written with `{}`.
* **Function**: a named block of code you can run again.
* **Class**: a template for making objects.

## Code

Create `basics.py`:

```python
name = "Ana"
tasks = ["Learn Python", "Learn Flaxon"]
settings = {"theme": "dark", "size": 2}

def greet(person):
    return f"Hi, {person}!"

class Task:
    def __init__(self, title):
        self.title = title
        self.done = False

print(greet(name))
print(len(tasks), "tasks; theme:", settings["theme"])
first = Task(tasks[0])
first.done = True
print(first.title, first.done)
```

The indented lines belong to the line above them. Use four spaces.

## Run it

In your terminal:

```bash
python basics.py
```

You should see:

```text
Hi, Ana!
2 tasks; theme: dark
Learn Python True
```

## If it breaks

* **`IndentationError`.** Check that lines inside a function or class start with four spaces.
* **`NameError`.** A name is misspelled, or used before you created it.
* **`KeyError`.** The dictionary has no key with that name.

## Exercise

Add a third task and count how many are not done.

Show a solution

```python
tasks.append(Task("Sleep"))
print(sum(1 for t in tasks if not t.done))
```

## Recap

Lists hold many things, dictionaries label them, functions reuse work, and classes describe objects.

Mark as done [All lessons](index.html)

[Download this lesson's code](../../downloads/learn/lesson-02.zip)
