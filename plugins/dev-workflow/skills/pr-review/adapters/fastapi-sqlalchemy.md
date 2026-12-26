# FastAPI and SQLAlchemy adapter

Use together with [python.md](python.md). Each item is a lead to verify, not a finding.

## Data isolation

- Query by id with no ownership predicate, `session.get` included. A new id route needs a test with
  two users.
- Response model exposing more than the client needs; write schema that lets the client set the
  owner, ids or state.
- If the OpenAPI document is committed, check that it matches the routes, with the project's check
  command.

## Sessions

- A second session while the request session is open (pool exhaustion).
- A connection held across a slow external call.
- Commit in the exit code of a `yield` dependency: it can fail after the client saw success.
- One `AsyncSession` shared by concurrent tasks; lazy load of a relationship (implicit I/O).
- Query inside a loop (N+1). Check-then-insert without a unique constraint.

## Models and migrations

Read every migration line by line.

- A rename written as drop plus add (data loss).
- Foreign key with no decision on delete, or none tested: it can block or leave behind a deletion.
- `NOT NULL` column without a default on a filled table; index without `CONCURRENTLY` or unvalidated
  constraint on a large PostgreSQL table (lock).
- Model change without migration; downgrade that loses data silently.

## Extra check

With Ruff, add the `FAST` rules to the extra check of the Python adapter.
