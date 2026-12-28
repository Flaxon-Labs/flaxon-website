# Lesson 1: The terminal, folders and an editor

## What you will build

A folder for your course work, and your first Python file.

## New words

* **Terminal**: a window where you type commands.
* **Folder**: a place that holds files. Also called a directory.
* **Editor**: a program for writing code. VS Code is a good free one.

## Code

Open a terminal. On **Windows** search for PowerShell. On **macOS** or **Linux** open Terminal. Then type:

```bash
mkdir flaxon-course
cd flaxon-course
```

`mkdir` makes a folder. `cd` moves into it. Open this folder in your editor and create a file named `hello.py`:

`hello.py`:

```python
print("Hello, Flaxon!")
```

## Run it

In your terminal:

```bash
python hello.py
```

You should see:

```text
Hello, Flaxon!
```

If `python` is not found, try `python3` (macOS, Linux) or `py` (Windows).

## If it breaks

* **`python` is not recognized.** Install Python 3.11 or newer. On Windows, tick *Add Python to PATH*.
* **`No such file or directory`.** Your terminal is in another folder. Use `cd flaxon-course`.
* **Nothing is printed.** Save the file, then run it again.

## Exercise

Make it print your own name.

Show a solution

```python
print("Hello, Ana!")
```

## Recap

You can open a terminal, move into a folder and run a Python file.

Mark as done [All lessons](index.html)

[Download this lesson's code](../../downloads/learn/lesson-01.zip)
