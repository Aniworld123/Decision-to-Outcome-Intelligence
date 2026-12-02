# OPSMIND API

FastAPI service implementing the first Decision Ledger MVP endpoints.

## Local development

```bash
python -m venv .venv
source .venv/bin/activate  # Windows: .venv\\Scripts\\activate
pip install -r requirements.txt
uvicorn app.main:app --reload --port 8000
```

Configure `DATABASE_URL` as needed. Docker Compose supplies a local PostgreSQL database.

## Decision Ledger routes

| Method | Route | Purpose |
|---|---|---|
| POST | `/api/v1/decisions` | Create decision and revision 1 |
| GET | `/api/v1/decisions` | Search/list with pagination |
| GET | `/api/v1/decisions/{id}` | Read decision, history, evidence, commitments |
| PATCH | `/api/v1/decisions/{id}` | Revise decision and append revision |
| POST | `/api/v1/decisions/{id}/evidence` | Register evidence metadata |
| POST | `/api/v1/decisions/{id}/commitments` | Add an owned commitment |

Interactive OpenAPI: http://localhost:8000/docs

## Security limitation

This first MVP has no user authentication or role-based access control. It is intended only for local evaluation with synthetic data. Do not expose it to the public internet or use confidential/production company data. Authentication, RBAC, tenant isolation, versioned migrations, and hardened evidence storage are required before production use.

## Tests

```bash
pytest -q
```
