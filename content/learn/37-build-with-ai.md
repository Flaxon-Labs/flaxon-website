# Lesson 37: Build the next feature with AI, then check it

## What you will build
A due date for tasks, written with help and verified by you.

## New words
- **Prompt**: what you ask an AI tool.
- **Verify**: prove it works instead of trusting it.

## Code
Give your tool the docs first, as on [Use Flaxon with AI](../../ai.html). Then ask:

```text
This is a Flaxon 0.4.0 project. Add an optional due_date to Task.
Keep the owner checks. Change only models.py and modules/tasks/module.py.
Add a test that a second user cannot set another user's due date.
Do not guess API names: check the installed package.
```

## Run it
Before accepting the answer:

- [ ] Read every changed line.
- [ ] `python management.py makemigrations`, then read the migration before `migrate`.
- [ ] `python management.py check`.
- [ ] Run the tests.
- [ ] Try it as a second user.

## If it breaks
- **Unknown function or import.** The tool guessed. Paste the error and ask it to check the package.
- **Owner filter removed.** Reject the change.
- **Migration drops data.** Stop and ask why.

## Exercise
Ask for a route that lists overdue tasks, and check it only shows your own.

<details markdown="1">
<summary>Show a solution</summary>

The query must include `project__owner_id=user.id`.

</details>

## Recap
You can now build, protect, test and deploy a Flaxon app. You are responsible for the code you accept, whoever wrote it.
