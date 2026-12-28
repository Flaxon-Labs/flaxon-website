from show import client, done, show
from app import app

c = client(app)
show(c, "POST", "/api/tasks/", {"title": "Buy milk"})
show(c, "GET", "/api/tasks/")
show(c, "PATCH", "/api/tasks/1", {"done": True})
show(c, "DELETE", "/api/tasks/1")
show(c, "DELETE", "/api/tasks/1")
done(c)
