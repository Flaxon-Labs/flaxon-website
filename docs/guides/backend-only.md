# Use Flaxon as a backend

Flaxon supports standalone JSON APIs and WebSocket services as well as full-stack applications. Keep your frontend in React, a mobile app, or another service, and use Flaxon for the HTTP boundary.

## Install and run a JSON API

```bash
pip install "flaxon[standard]"
```

Create `app.py`:

```python
from flaxon import Flaxon

app = Flaxon("hello-api", debug=True)

@app.get("/")
async def home():
    return {"message": "Hello from Flaxon"}

@app.get("/users/<int:user_id>")
async def get_user(user_id: int):
    return {"id": user_id}
```

```bash
flaxon run app:app --reload
```

Open <http://127.0.0.1:8000/>. These routes return JSON; you do not need to create Teloce components, templates, or an Admin dashboard.

## Continue with your client

* [Basic API: routing and validation](../examples/basic-api.html)
* [React backend: connect a separate frontend](../examples/react-backend.html)
* [Android backend: mobile application services](../examples/android-backend.html)
* [WebSocket chat: real-time messaging](../examples/websocket-chat.html)
* [Middleware and CORS](../core-concepts/middleware.html)
* [Security configuration](../security.html)
* [Deployment](../deployment.html)

Use explicit allowed origins for browser clients. For production, disable debug and reload, configure secrets and persistent/shared infrastructure, and follow the deployment guide.

## Add full-stack features when you need them

You can add [Jinax server-rendered pages](jinax.html), [Teloce components](../fullstack/index.html), and [Admin and CMS](admin-cms.html) to an API application. The backend guides remain useful for either approach.
