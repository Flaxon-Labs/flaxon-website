# Lesson 34: Debugging

## What you will build
A routine for finding what is wrong.

## New words
- **Traceback**: Python's list of where an error happened.
- **Route list**: every address your app answers.

## Code
No new code. Use the app from lesson 29.

## Run it
```bash
flaxon routes app:app
flaxon doctor app:app
```

`routes` lists every address. `doctor` checks that the app imports and has routes. In a project from `flaxon new`, also run `python management.py check`.

When something fails: read the **last** line of the traceback, then find the last line that names **your** file.

## If it breaks
- **`doctor` says an argument is required.** Give it `app:app`.
- **No traceback in the browser.** Read the terminal.
- **Old behaviour.** Save the file and use `--reload`.

## Exercise
Break a route name on purpose and find it with these steps.

<details markdown="1">
<summary>Show a solution</summary>

Rename the function's argument so it differs from the `<...>` name, then read the error.

</details>

## Recap
Reproduce, read the last line, change one thing, test again. Never run a public site with debug on.
