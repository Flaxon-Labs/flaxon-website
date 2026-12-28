from show import client, done, show
from app import app

c = client(app)
show(c, "GET", "/")
show(c, "GET", "/missing")
done(c)
