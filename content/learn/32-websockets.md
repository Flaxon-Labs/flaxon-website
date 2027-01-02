# Lesson 32: WebSockets: instant updates

## What you will build
A channel that sends each new task to every open page.

## New words
- **WebSocket**: a connection that stays open, so the server can send at any time.

## Code
`app.py`:

```python
@@file app.py@@
```

## Run it
Make a new folder `live-demo` for this lesson. From inside it:

```bash
flaxon run app:app --reload
```

In two browser tabs on `http://127.0.0.1:8000`, open the Console and run:

```js
ws = new WebSocket("ws://127.0.0.1:8000/ws");
ws.onmessage = (event) => console.log(event.data);
```

Then in one tab run `ws.send("Buy milk")`. Both print it. A script that calls it gets:

```text
@@file output.txt@@
```

## If it breaks
- **Connection fails.** Use `ws://` locally and `wss://` with HTTPS.
- **Only the sender receives.** Loop over all connections.
- **Nothing arrives.** Wait for the connection to open before sending.

## Exercise
Ignore empty messages.

<details markdown="1">
<summary>Show a solution</summary>

```python
if not text.strip():
    continue
```

</details>

## Recap
Anyone can connect to this one. Before publishing, check who is connecting and where from.
