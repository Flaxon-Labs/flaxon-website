# Lesson 20: Calling your API

## What you will build
The page saves tasks on the server, so a reload keeps them.

## New words
- **fetch**: the browser function that sends a request.
- **mounted**: code that runs when the component first appears.

## Code
In `ui-app`, replace `app.py`:

```python
@@file app.py@@
```

Replace `ui/app.html`:

```html
@@file ui/app.html@@
```

## Run it
From the `ui-app` folder:

```bash
flaxon run app:app --reload
```

Open `http://127.0.0.1:8000`. Add a task, then reload. It is still there, until you restart the server, because it lives in memory.

The server replies:

```text
@@file output.txt@@
```

## If it breaks
- **The list is empty.** Open the Console and the Network tab. `/api/tasks` should return `200`.
- **`422`.** The title is empty or too long.
- **The page does not update.** Call `await this.load()` after saving.

## Exercise
Show the number of tasks under the heading.

<details markdown="1">
<summary>Show a solution</summary>

```html
<p>{{ tasks.length }} tasks</p>
```

</details>

## Recap
The page asks your API for data and sends changes back. The server still checks every value.
