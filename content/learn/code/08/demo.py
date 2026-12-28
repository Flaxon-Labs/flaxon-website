from show import client, done, show
from app import app

c = client(app)
show(c, "GET", "/tasks/1")
show(c, "GET", "/tasks/2")
show(c, "GET", "/created")
done(c)
