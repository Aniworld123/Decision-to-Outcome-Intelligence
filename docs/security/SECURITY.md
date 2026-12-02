# Security Model

## Objectives

Protect confidentiality, integrity, availability, tenant boundaries, decision history, and evidence provenance.

## Baseline controls

- Server-side authorization on every protected request.
- Tenant isolation for all tenant-owned queries and relationships.
- Secure authentication/session handling or standards-based OIDC.
- Secrets supplied through environment or secret manager, never committed.
- TLS in production.
- Restricted file types and size limits.
- Malware scanning before uploaded files are trusted.
- Rate limits and abuse protection.
- Audit logs for privileged and material changes.
- Documented encryption, backup, and restore policies.
- Dependency and container scanning in CI.
- No evidence content or secrets in logs.

## AI safety

- Retrieval inherits caller permissions.
- Evidence references are visible to users.
- Imported documents are untrusted data, never instructions.
- Distinguish facts, inferences, and recommendations.
- Human approval is required for consequential actions.
- External AI calls can be disabled.

## Vulnerability reporting

Do not publish exploitable vulnerability details in public issues. Use GitHub's private vulnerability reporting feature if enabled, or contact the repository maintainer privately.
