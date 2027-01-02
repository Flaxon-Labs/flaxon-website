# Lesson 20: Calling your API

## What you will build

The page saves tasks on the server, so a reload keeps them.

## New words

* **fetch**: the browser function that sends a request.
* **mounted**: code that runs when the component first appears.

## Code

In `ui-app`, replace `app.py`:

```python
from pathlib import Path

from flaxon import Flaxon, JSONResponse, Request
from flaxon.validation import Schema, StrField

app = Flaxon("tasks")
app.use_teloce(project_root=Path(__file__).parent, ui_dir="ui", title="Tasks")

TASKS = ["Learn Flaxon"]

class NewTask(Schema):
    title = StrField(required=True, min_length=1, max_length=50)

@app.get("/api/tasks")
async def list_tasks():
    return {"items": TASKS}

@app.post("/api/tasks")
async def add_task(data: NewTask):
    TASKS.append(data.title)
    return JSONResponse({"title": data.title}, status_code=201)

@app.get("/")
async def home(request: Request):
    return await request.compile("app.html")
```

Replace `ui/app.html`:

```html
<template>
  <main>
    <h1>Tasks</h1>
    <form @submit.prevent="addTask">
      <input id="title" v-model="title" placeholder="New task" />
      <button type="submit">Add</button>
    </form>
    <p>{{ message }}</p>
    <ul>
      <li v-for="(task, index) in tasks" :key="index">{{ task }}</li>
    </ul>
  </main>
</template>

<script lang="ts">
export default {
  data() {
    return { title: "", message: "", tasks: [] as string[] };
  },
  async mounted() {
    await this.load();
  },
  methods: {
    async load() {
      const response = await fetch("/api/tasks");
      const data = await response.json();
      this.tasks = data.items;
    },
    async addTask() {
      const response = await fetch("/api/tasks", {
        method: "POST",
        headers: { "Content-Type": "application/json" },
        body: JSON.stringify({ title: this.title }),
      });
      if (!response.ok) {
        this.message = "Please type a task of up to 50 characters.";
        return;
      }
      this.title = "";
      this.message = "";
      await this.load();
    },
  },
};
</script>
```

## Run it

From the `ui-app` folder:

```bash
flaxon run app:app --reload
```

Open `http://127.0.0.1:8000`. Add a task, then reload. It is still there, until you restart the server, because it lives in memory.

The server replies:

```text
GET /api/tasks -> 200 {"items":["Learn Flaxon"]}
POST /api/tasks -> 201
POST /api/tasks -> 422
GET /api/tasks -> 200 {"items":["Learn Flaxon","Buy milk"]}
```

## If it breaks

* **The list is empty.** Open the Console and the Network tab. `/api/tasks` should return `200`.
* **`422`.** The title is empty or too long.
* **The page does not update.** Call `await this.load()` after saving.

## Exercise

Show the number of tasks under the heading.

Show a solution

```html
<p>{{ tasks.length }} tasks</p>
```

## Recap

The page asks your API for data and sends changes back. The server still checks every value.

Mark as done [All lessons](index.html)

[Download this lesson's code](../../downloads/learn/lesson-20.zip)
