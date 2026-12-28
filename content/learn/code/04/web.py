import json

request = {"method": "GET", "path": "/tasks/1"}
response = {"status": 200, "body": {"id": 1, "title": "Learn Flaxon"}}

text = json.dumps(response["body"])
print(request["method"], request["path"], "->", response["status"])
print(text)
print(json.loads(text)["title"])
