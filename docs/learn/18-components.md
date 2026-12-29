# Lesson 18: Your first Teloce component

## What you will build

A page drawn in the browser from a component.

## New words

* **Component**: a file holding a piece of page: its HTML, its code and its style.
* **Prop**: a value passed into a component. Here Python passes `owner`.

## Code

In `flaxon-course`, make `ui-app/ui/`. Create `ui-app/app.py`:

```python
from pathlib import Path

from flaxon import Flaxon, Request

app = Flaxon("tasks")
app.use_teloce(project_root=Path(__file__).parent, ui_dir="ui", title="Tasks")

@app.get("/")
async def home(request: Request):
    return await request.compile("app.html", {"owner": "Ana"})
```

`ui-app/ui/app.html`:

```html
<template>
  <main>
    <h1>{{ owner }}'s tasks</h1>
    <ul>
      <li v-for="task in tasks" :key="task">{{ task }}</li>
    </ul>
  </main>
</template>

<script lang="ts">
export default {
  props: ["owner"],
  data() {
    return { tasks: ["Learn Flaxon", "Build a page"] };
  },
};
</script>

<style scoped>
main { font-family: sans-serif; margin: 2rem; }
</style>
```

## Run it

From the `ui-app` folder:

```bash
flaxon run app:app --reload
```

Open `http://127.0.0.1:8000`. You should see **Ana's tasks** and a list of two tasks.

## If it breaks

* **A blank page.** Open the browser's developer tools and read the Console.
* **A compile error.** Read the file and line in the terminal. A tag is often not closed.
* **`No module named teloce`.** Run `python -m pip install "flaxon[standard]"`.

## Exercise

Change the owner to your name.

Show a solution

In `app.py`, use `{"owner": "Sam"}`.

## Recap

Python passes data, and Teloce draws it. `v-for` repeats an element.

Mark as done [All lessons](index.html)

[Download this lesson's code](../../downloads/learn/lesson-18.zip)
