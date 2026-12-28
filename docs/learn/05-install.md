# Lesson 5: Install Flaxon

## What you will build

A private Python environment with Flaxon in it.

## New words

* **Virtual environment**: a folder that keeps one project's packages apart from others.
* **pip**: the tool that installs Python packages.

## Code

Inside `flaxon-course`, on **macOS or Linux**:

```bash
python3 -m venv .venv
source .venv/bin/activate
python -m pip install "flaxon[standard]"
```

On **Windows PowerShell**:

```powershell
py -m venv .venv
.\.venv\Scripts\Activate.ps1
python -m pip install "flaxon[standard]"
```

Then create `check.py`:

```python
import flaxon

print("Flaxon", flaxon.__version__)
```

## Run it

In your terminal:

```bash
python check.py
```

You should see:

```text
Flaxon 0.4.0
```

A newer version number is fine.

## If it breaks

* **PowerShell says running scripts is disabled.** Run `Set-ExecutionPolicy -Scope Process RemoteSigned`, then activate again.
* **`No module named flaxon`.** The environment is not active. Look for `(.venv)` at the start of your prompt.
* **pip cannot download.** Check your internet connection.

## Exercise

Run `flaxon --help` and find the `new` command.

Show a solution

```bash
flaxon --help
```

## Recap

Activate `.venv` each time you open a new terminal.

Mark as done [All lessons](index.html)

[Download this lesson's code](../../downloads/learn/lesson-05.zip)
