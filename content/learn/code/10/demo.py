from show import client, done, show
from app import app

c = client(app)
show(c, "POST", "/tasks", {"title": "Buy milk"})
show(c, "GET", "/openapi.json", status_only=True)
show(c, "GET", "/docs", status_only=True)
done(c)
