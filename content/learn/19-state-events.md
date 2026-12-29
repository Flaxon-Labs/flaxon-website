# Lesson 19: State and events

## What you will build
A form that adds tasks without reloading the page.

## New words
- **State**: values the component remembers, returned by `data()`.
- **Event**: something the user does, such as submitting a form.

## Code
Keep `ui-app`. Replace `ui/app.html`:

```html
@@file ui/app.html@@
```

`v-model` keeps the input and `title` the same. `@submit.prevent` calls your method without reloading.

## Run it
From the `ui-app` folder:

```bash
flaxon run app:app --reload
```

Open `http://127.0.0.1:8000`. Type a task and press **Add**. The list and the count change. A reload forgets new tasks: lesson 20 saves them through your API.

## If it breaks
- **The page reloads.** Check `@submit.prevent`.
- **The input does not clear.** Set `this.title = ""`.
- **The same task cannot be added twice.** That is deliberate: each `:key` must be different.

## Exercise
Add a **Clear** button that empties the list.

<details markdown="1">
<summary>Show a solution</summary>

```html
<button type="button" @click="tasks = []">Clear</button>
```

</details>

## Recap
Change the state and the page updates itself. Lessons 20 onwards are not written yet: see the [full-stack course](../fullstack/index.html).
