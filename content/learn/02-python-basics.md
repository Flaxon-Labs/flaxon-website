# Lesson 2: Python you need: values, functions and classes

## What you will build
A tiny task list in plain Python.

## New words
- **Variable**: a name for a value.
- **Dictionary**: pairs of keys and values, written with `{}`.
- **Function**: a named block of code you can run again.
- **Class**: a template for making objects.

## Code
Create `basics.py`:

```python
@@file basics.py@@
```

The indented lines belong to the line above them. Use four spaces.

## Run it
In your terminal:

```bash
python basics.py
```

You should see:

```text
@@file output.txt@@
```

## If it breaks
- **`IndentationError`.** Check that lines inside a function or class start with four spaces.
- **`NameError`.** A name is misspelled, or used before you created it.
- **`KeyError`.** The dictionary has no key with that name.

## Exercise
Add a third task and count how many are not done.

<details markdown="1">
<summary>Show a solution</summary>

```python
tasks.append(Task("Sleep"))
print(sum(1 for t in tasks if not t.done))
```

</details>

## Recap
Lists hold many things, dictionaries label them, functions reuse work, and classes describe objects.
