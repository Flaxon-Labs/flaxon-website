from show import client, done, show
from app import app

c = client(app)
show(c, "POST", "/tasks", {"title": "Buy milk"})
show(c, "POST", "/tasks", {})
done(c)
