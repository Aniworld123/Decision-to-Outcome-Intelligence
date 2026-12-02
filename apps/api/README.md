# OPSMIND API

FastAPI service implementing the first Decision Ledger MVP endpoints.

## Local development

```bash
python -m venv .venv
source .venv/bin/activate  # Windows: .venv\Scripts\activate
pip install -r requirements.txt
uvicorn app.main:app --reload --port 8000
```

Set `DATABASE_URL` if you want to use PostgreSQL. Without it, the application uses the default local PostgreSQL URL from settings; tests use isolated SQLite databases.

- Health: http://localhost:8000/health
- OpenAPI: http://localhost:8000/docs

## Decision Ledger routes

- `POST /api/v1/decisions`
- `GET /api/v1/decisions`
- `GET /api/v1/decisions/{decision_id}`
- `PATCH /api/v1/decisions/{decision_id}`
- `POST /api/v1/decisions/{decision_id}/evidence`
- `POST /api/v1/decisions/{decision_id}/commitments`

## Security limitation

This first MVP has no user authentication or organization-level authorization. Do not expose it to the public internet or use confidential/production company data. Bind it to localhost for local evaluation. Authentication, RBAC, tenant isolation, migrations, and hardened evidence storage are required before production use.
