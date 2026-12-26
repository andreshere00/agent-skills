# External integrations

- Secrets come from the environment or a secrets manager, in a type that masks them. Never in logs,
  exceptions, `repr` or fixtures.
- Expose only the operations the product needs, through one allowlist. In a read-only integration,
  no write request can be built.
- Every external call has a timeout. Retry with backoff only what is safe to repeat.
- Map provider failures to the project's own errors, and keep apart at least: needs new
  authentication, unavailable, and unexpected format. A failed sync must not look like empty data.
- Record the source of each datum (provider and channel).
- Imports are idempotent: deduplicate by a natural key. If the provider's reference is not stable,
  use a hash of the content.
- Keep recorded, anonymised fixtures and a contract test that fails when the provider changes its
  format.
