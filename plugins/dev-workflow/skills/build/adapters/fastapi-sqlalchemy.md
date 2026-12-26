# FastAPI and SQLAlchemy adapter

Use together with [python.md](python.md). Apply only the part the project uses.

## Layers

Keep the project's layers. Default for a new service: `routers/` (no logic) -> `services/` ->
`repositories/` (the only place with queries) -> `adapters/<provider>/`. Pydantic schemas stay
separate from SQLAlchemy models.

## Routes

- Every route has a `response_model`, a tag and a stable `operation_id`, since generated clients
  depend on it. The docstring is the OpenAPI description.
- Return data, enum codes and error codes. Leave user-facing text to the client unless the project
  localises on the server.
- If the OpenAPI document is committed, regenerate it with the project's script in the same change
  as the route or schema. Never edit it by hand.
- Any route that takes an id checks that the caller may see it, and has a test with two users.

## Async and sessions

- Use an async HTTP client (`httpx.AsyncClient`) in async code; wrap a sync library with
  `asyncio.to_thread`.
- SQLAlchemy 2.0 `select()` style. One session per request: a second one opened at the same time can
  exhaust the pool. Do not hold a connection across a slow external call.

## Models and migrations

- A model change ships with its migration. Read the generated migration line by line: a rename
  detected as drop plus add loses data.
- State what a foreign key does on delete, and test it.
- A `NOT NULL` column on a table with rows needs a default or a backfill.
