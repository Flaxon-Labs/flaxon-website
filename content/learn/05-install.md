# Lesson 5: Install Flaxon

## What you will build
A private Python environment with Flaxon in it.

## New words
- **Virtual environment**: a folder that keeps one project's packages apart from others.
- **pip**: the tool that installs Python packages.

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
@@file check.py@@
```

## Run it
In your terminal:

```bash
python check.py
```

You should see:

```text
@@file output.txt@@
```

A newer version number is fine.

## If it breaks
- **PowerShell says running scripts is disabled.** Run `Set-ExecutionPolicy -Scope Process RemoteSigned`, then activate again.
- **`No module named flaxon`.** The environment is not active. Look for `(.venv)` at the start of your prompt.
- **pip cannot download.** Check your internet connection.

## Exercise
Run `flaxon --help` and find the `new` command.

<details markdown="1">
<summary>Show a solution</summary>

```bash
flaxon --help
```

</details>

## Recap
Activate `.venv` each time you open a new terminal.
