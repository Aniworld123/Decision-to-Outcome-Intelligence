# OPSMIND — Decision-to-Outcome Intelligence

<p align="center">
  <img src="docs/assets/opsmind-hero.svg" alt="OPSMIND — Decision-to-Outcome Intelligence" width="100%" />
</p>

<p align="center">
  <strong>The intelligence layer connecting enterprise decisions to business outcomes.</strong>
</p>

<p align="center">
  <a href="https://github.com/Aniworld123/Decision-to-Outcome-Intelligence/actions/workflows/api-tests.yml"><img src="https://github.com/Aniworld123/Decision-to-Outcome-Intelligence/actions/workflows/api-tests.yml/badge.svg" alt="API tests" /></a>
  <a href="https://github.com/Aniworld123/Decision-to-Outcome-Intelligence/actions/workflows/web-build.yml"><img src="https://github.com/Aniworld123/Decision-to-Outcome-Intelligence/actions/workflows/web-build.yml/badge.svg" alt="Web build" /></a>
</p>

OPSMIND is an open-source operational intelligence platform designed to connect business objectives, decisions, commitments, execution, dependencies, evidence, risks, and measured outcomes into an auditable model.

> **Project stage:** Decision Ledger MVP foundation. It is a local evaluation build and is not production-ready.

## Why OPSMIND?

Business context is fragmented across meetings, email, documents, spreadsheets, and specialist systems. OPSMIND aims to help organizations answer:

1. What is happening?
2. Why is it happening?
3. Which decisions, teams, people, and dependencies are involved?
4. What is at risk, and what evidence supports that assessment?
5. Did execution produce the intended outcome?

Its product thesis is **decision-to-outcome traceability** — not another ERP, CRM, task manager, or chatbot.

## Current working slice: Decision Ledger

The first vertical slice is implemented in the API and local web workspace:

- Create, list, read, and revise decision records.
- Preserve revision snapshots and basic audit entries.
- Register evidence metadata with an optional source URL.
- Add owner-assigned commitments to a decision.
- Browse and inspect decision history in the web UI.

API routes are documented in [apps/api/README.md](apps/api/README.md) and exposed through OpenAPI at `/docs` when running locally.

## MVP capabilities

- **Decision Ledger:** record decisions, rationale, owners, revisions, and evidence.
- **Commitments & Dependencies:** connect decisions to owned work and upstream blockers.
- **Relationship Graph:** traverse typed relationships between objectives, decisions, tasks, risks, evidence, and outcomes.
- **Explainable Risk Radar:** start with deterministic rules whose inputs and triggering conditions are visible.
- **Auditability:** preserve who changed what and when.

The first API slice supports creating, listing, reading, and revising decisions, plus attaching evidence metadata and commitments. The web app includes a local Decision Ledger workspace.

AI is optional and must not be the source of truth. AI explanations must cite authorized evidence and remain subject to human review.

## Repository structure

```text
apps/
  api/                 FastAPI service
  web/                 Next.js web application
docs/
  assets/              Repository illustrations
  product/             Product requirements
  architecture/        Architecture and domain model
  api/                 API conventions
  security/            Security principles
examples/              Synthetic use cases
infra/                 Local development support
.github/               CI and contribution templates
```

## Quick start

### Prerequisites
- Docker Engine and Docker Compose
- Node.js 22+ (for local frontend development)
- Python 3.12+ (for local backend development)

### Run infrastructure and services

```bash
cp .env.example .env
docker compose up --build
```

- Web: http://localhost:3000
- Decision Ledger API: http://localhost:8000/api/v1/decisions
- API docs: http://localhost:8000/docs
- Health: http://localhost:8000/health

The current MVP supports the first Decision Ledger workflow. Database schema creation is automatic only in development mode; reviewed migrations, authentication, RBAC, tenant isolation, and hardened evidence storage are still required.

## Product principles

- Evidence-first: material assertions link to inspectable source records.
- Decision-centric: decisions and rationale are first-class records.
- Accountability-aware: ownership is explicit, not inferred.
- Outcome-driven: execution is connected to measurable results.
- Explainable: alerts expose their rule and input records.
- Human-in-control: no autonomous approvals or high-impact personnel decisions.
- Secure-by-default: tenant isolation, least privilege, and auditability.

## Documentation

- [Product requirements](docs/product/PRD.md)
- [Architecture](docs/architecture/ARCHITECTURE.md)
- [Domain and database model](docs/architecture/DATABASE_SCHEMA.md)
- [Event specification](docs/architecture/EVENT_SPEC.md)
- [API conventions](docs/api/API_CONVENTIONS.md)
- [Security model](docs/security/SECURITY.md)
- [Roadmap](ROADMAP.md)

## License

Apache-2.0. See [LICENSE](LICENSE).

## Contributing

See [CONTRIBUTING.md](CONTRIBUTING.md). Product and architecture discussions are especially welcome while the project is in its early stage.
