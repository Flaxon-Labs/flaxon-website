# Lesson 18: Your first Teloce component

## What you will build
A page drawn in the browser from a component.

## New words
- **Component**: a file holding a piece of page: its HTML, its code and its style.
- **Prop**: a value passed into a component. Here Python passes `owner`.

## Code
In `flaxon-course`, make `ui-app/ui/`. Create `ui-app/app.py`:

```python
@@file app.py@@
```

`ui-app/ui/app.html`:

```html
@@file ui/app.html@@
```

## Run it
From the `ui-app` folder:

```bash
flaxon run app:app --reload
```

Open `http://127.0.0.1:8000`. You should see **Ana's tasks** and a list of two tasks.

## If it breaks
- **A blank page.** Open the browser's developer tools and read the Console.
- **A compile error.** Read the file and line in the terminal. A tag is often not closed.
- **`No module named teloce`.** Run `python -m pip install "flaxon[standard]"`.

## Exercise
Change the owner to your name.

<details markdown="1">
<summary>Show a solution</summary>

In `app.py`, use `{"owner": "Sam"}`.

</details>

## Recap
Python passes data, and Teloce draws it. `v-for` repeats an element.
