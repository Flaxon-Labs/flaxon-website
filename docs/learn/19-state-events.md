# Lesson 19: State and events

## What you will build

A form that adds tasks without reloading the page.

## New words

* **State**: values the component remembers, returned by `data()`.
* **Event**: something the user does, such as submitting a form.

## Code

Keep `ui-app`. Replace `ui/app.html`:

```html
<template>
  <main>
    <h1>{{ owner }}'s tasks</h1>
    <form @submit.prevent="addTask">
      <input id="title" v-model="title" placeholder="New task" />
      <button type="submit">Add</button>
    </form>
    <ul>
      <li v-for="task in tasks" :key="task">{{ task }}</li>
    </ul>
    <p>{{ tasks.length }} tasks</p>
  </main>
</template>

<script lang="ts">
export default {
  props: ["owner"],
  data() {
    return { title: "", tasks: ["Learn Flaxon"] };
  },
  methods: {
    addTask() {
      const name = this.title.trim();
      if (!name || this.tasks.includes(name)) return;
      this.tasks = [...this.tasks, name];
      this.title = "";
    },
  },
};
</script>
```

`v-model` keeps the input and `title` the same. `@submit.prevent` calls your method without reloading.

## Run it

From the `ui-app` folder:

```bash
flaxon run app:app --reload
```

Open `http://127.0.0.1:8000`. Type a task and press **Add**. The list and the count change. A reload forgets new tasks: lesson 20 saves them through your API.

## If it breaks

* **The page reloads.** Check `@submit.prevent`.
* **The input does not clear.** Set `this.title = ""`.
* **The same task cannot be added twice.** That is deliberate: each `:key` must be different.

## Exercise

Add a **Clear** button that empties the list.

Show a solution

```html
<button type="button" @click="tasks = []">Clear</button>
```

## Recap

Change the state and the page updates itself. Lessons 20 onwards are not written yet: see the [full-stack course](../fullstack/index.html).

Mark as done [All lessons](index.html)

[Download this lesson's code](../../downloads/learn/lesson-19.zip)
