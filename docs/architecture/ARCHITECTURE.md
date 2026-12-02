# Architecture

**Status:** Proposed architecture v0.1

## 1. Approach

Start with a modular monolith. Preserve explicit domain boundaries and stable APIs; extract services only when measured scale, security isolation, or team ownership justifies it.

## 2. Components

- Web app: dashboard, decision ledger, relationship explorer, risk views.
- API: authentication context, authorization, validation, versioned REST endpoints.
- Domain modules: organizations, decisions, commitments, tasks, evidence, relationships, risks, outcomes.
- Event/outbox: append-only business events and reliable publication.
- Risk engine: deterministic rules with recorded rule versions and input references.
- Integrations: CSV, webhooks, and external systems in later phases.
- Optional AI: permission-aware retrieval and evidence-grounded explanations.

## 3. Data

PostgreSQL is the system of record. Start with typed relational edges and recursive queries. Do not adopt a dedicated graph database until workloads justify it.

Object storage holds evidence files; the database stores metadata, checksums, access policy references, and object keys.

Redis is optional for background jobs and caching, never the authoritative business event store.

## 4. Event flow

1. Client sends a versioned API request.
2. Authentication resolves user and organization context.
3. Authorization checks roles and object-level access.
4. Domain service validates invariants.
5. A transaction writes domain state, audit record, and outbox event.
6. Workers publish events and perform derived calculations.
7. Risk rules evaluate and store alerts with input references.
8. The client reads updated status and evidence.

Use a transactional outbox to avoid database/message dual-write inconsistency.

## 5. Relationship model

A relationship edge contains:
- id, organization_id
- source_type, source_id
- relationship_type
- target_type, target_id
- created_by, created_at
- optional valid_from, valid_to, evidence_id

Relationship types are enumerated and validated. Cross-tenant edges are prohibited.

## 6. Event envelope

Use CloudEvents-compatible envelopes where practical. Include event_id, event_type, source, subject, time, schema_version, organization_id, actor_id, correlation_id, causation_id, and data.

Corrections are represented as new events, not silent history rewrites.

## 7. AI boundary

AI is an optional consumer of authorized records. It must respect tenant and object-level access, return evidence references, distinguish facts/inferences/suggestions, communicate uncertainty, and never autonomously execute high-impact actions.

## 8. Security baseline

- Server-side authorization for every protected resource.
- Tenant filters on all tenant-owned queries.
- Secure session/token handling.
- File validation and malware scanning before trusting uploads.
- Secrets never committed or logged.
- Audit logs for privileged and material changes.
- Rate limits and request size limits.
- Explicit tests for authorization failures.

## 9. Observability

Use structured logs, metrics, traces, and correlation IDs. Prefer OpenTelemetry conventions. Do not log evidence contents or unnecessary personal data.
