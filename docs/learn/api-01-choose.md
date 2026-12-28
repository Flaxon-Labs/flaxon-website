# Backend only: use Flaxon like Flask or FastAPI

You do not need pages, Teloce or Admin. Flaxon works as a plain API framework. Do lessons 1 to 10 first: they are all backend.

## Pick a starter

| Command | You get | Use it when |
| --- | --- | --- |
| one `app.py`, as in lesson 6 | a single file | you are learning or it is tiny |
| `flaxon new myapi --template basic` | a single-file project | small services |
| `flaxon new myapi --template api` | modules, `/docs` and tests | an API without a database |
| `flaxon new myapi --template api-db` | the above plus models and migrations | most APIs |

## Coming from Flask or FastAPI

| Task | Flask | FastAPI | Flaxon |
| --- | --- | --- | --- |
| Route | `@app.get("/t/<int:id>")` | `@app.get("/t/{id}")` | `@app.get("/t/<int:id>")` |
| Group of routes | Blueprint | APIRouter | `FlaxonModule` |
| Attach a group | `register_blueprint` | `include_router` | `app.mount_module` |
| Read JSON | `request.get_json()` | a Pydantic model | a `Schema` argument, or `await request.json()` |
| Missing item | `abort(404)` | `HTTPException(404)` | `raise NotFound()` |
| Run | `flask run` | `uvicorn app:app` | `flaxon run app:app` |

Next: [build an API with a database](api-02-database.html).

Mark as done [All lessons](index.html)
