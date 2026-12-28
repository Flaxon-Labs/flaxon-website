# Lesson 4: How the web works

## What you will build

A look at one request and one response as data.

## New words

* **Request**: what the browser sends: a method and an address.
* **Response**: what the server sends back: a status code and content.
* **Status code**: `200` worked, `404` not found, `422` bad input, `500` the server failed.
* **JSON**: text that holds data, much like a Python dictionary.

## Code

Create `web.py`:

```python
import json

request = {"method": "GET", "path": "/tasks/1"}
response = {"status": 200, "body": {"id": 1, "title": "Learn Flaxon"}}

text = json.dumps(response["body"])
print(request["method"], request["path"], "->", response["status"])
print(text)
print(json.loads(text)["title"])
```

`GET` asks for data. `POST` sends new data. `PATCH` changes it. `DELETE` removes it.

## Run it

In your terminal:

```bash
python web.py
```

You should see:

```text
GET /tasks/1 -> 200
{"id": 1, "title": "Learn Flaxon"}
Learn Flaxon
```

## If it breaks

* **`TypeError: ... is not JSON serializable`.** JSON holds only text, numbers, true/false, null, lists and dictionaries.
* **Quotes differ from your dictionary.** That is normal: JSON always uses double quotes.
* **`KeyError`.** You asked for a key that the data does not have.

## Exercise

Add a `done` value to the body and print only that value.

Show a solution

```python
response["body"]["done"] = False
print(json.loads(json.dumps(response))["body"]["done"])
```

## Recap

A browser sends a request, your app returns a response, and they usually exchange JSON.

Mark as done [All lessons](index.html)

[Download this lesson's code](../../downloads/learn/lesson-04.zip)
