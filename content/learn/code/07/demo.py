from show import client, done, show
from app import app

c = client(app)
show(c, "GET", "/tasks/7")
show(c, "GET", "/tasks/abc")
show(c, "GET", "/hello?name=Ana")
show(c, "GET", "/pages")
show(c, "GET", "/pages?page=two")
done(c)
