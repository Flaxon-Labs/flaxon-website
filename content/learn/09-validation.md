# Lesson 9: Check the input

## What you will build
A route that accepts new tasks and rejects bad ones.

## New words
- **Schema**: a description of the data you accept.
- **Validation**: checking data before you use it.

## Code
`app.py`:

```python
@@file app.py@@
```

Because `data` is typed as `NewTask`, Flaxon reads the JSON body, checks it, and only then runs your function.

## Run it
Start the server from the folder that holds `app.py`:

```bash
flaxon run app:app --reload
```

Open these addresses at `http://127.0.0.1:8000`. The status code and reply should match:

```text
@@file output.txt@@
```

A browser address bar only sends `GET`. Use the `/docs` page from the next lesson to send `POST` requests.

## If it breaks
- **`422` with `This field is required.`** The JSON has no `title`.
- **`400` about valid JSON.** Use double quotes, and no comma after the last item.
- **`405`.** You sent `GET` to a route that only accepts `POST`.

## Exercise
Add an optional `notes` field of up to 200 characters.

<details markdown="1">
<summary>Show a solution</summary>

```python
notes = StrField(max_length=200)
```

</details>

## Recap
Describe the data once and let Flaxon reject the rest.
