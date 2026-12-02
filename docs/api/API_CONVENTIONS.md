# API Conventions

- All public endpoints are under `/api/v1`.
- Document endpoints with OpenAPI.
- Validate input at the API boundary.
- Enforce tenant and object-level authorization server-side.
- Paginate collection endpoints.
- Use idempotency keys for retryable writes where appropriate.
- Store timestamps in UTC.
- Support optimistic concurrency for revision-sensitive records.
- Return stable error codes and request IDs.
- Never expose stack traces, secrets, or internal database details to clients.
