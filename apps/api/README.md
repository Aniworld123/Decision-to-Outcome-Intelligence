# OPSMIND API

FastAPI service foundation.

## Local development

```bash
python -m venv .venv
source .venv/bin/activate  # Windows: .venv\Scripts\activate
pip install -r requirements.txt
uvicorn app.main:app --reload --port 8000
```

- Health: http://localhost:8000/health
- OpenAPI: http://localhost:8000/docs

Current implementation provides only the service shell and health endpoint. Domain APIs, persistence, authentication, and migrations are planned work — not yet implemented.
