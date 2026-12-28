from show import client, done, show
from app import app

c = client(app)
show(c, "POST", "/api/tasks/projects", {"name": "Home"})
show(c, "POST", "/api/tasks/projects/1", {"title": "Buy milk"})
show(c, "GET", "/api/tasks/projects/1")
show(c, "POST", "/api/tasks/projects/9", {"title": "Lost"})
done(c)
