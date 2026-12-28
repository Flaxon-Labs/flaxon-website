# Lesson 4: How the web works

## What you will build
A look at one request and one response as data.

## New words
- **Request**: what the browser sends: a method and an address.
- **Response**: what the server sends back: a status code and content.
- **Status code**: `200` worked, `404` not found, `422` bad input, `500` the server failed.
- **JSON**: text that holds data, much like a Python dictionary.

## Code
Create `web.py`:

```python
@@file web.py@@
```

`GET` asks for data. `POST` sends new data. `PATCH` changes it. `DELETE` removes it.

## Run it
In your terminal:

```bash
python web.py
```

You should see:

```text
@@file output.txt@@
```

## If it breaks
- **`TypeError: ... is not JSON serializable`.** JSON holds only text, numbers, true/false, null, lists and dictionaries.
- **Quotes differ from your dictionary.** That is normal: JSON always uses double quotes.
- **`KeyError`.** You asked for a key that the data does not have.

## Exercise
Add a `done` value to the body and print only that value.

<details markdown="1">
<summary>Show a solution</summary>

```python
response["body"]["done"] = False
print(json.loads(json.dumps(response))["body"]["done"])
```

</details>

## Recap
A browser sends a request, your app returns a response, and they usually exchange JSON.
