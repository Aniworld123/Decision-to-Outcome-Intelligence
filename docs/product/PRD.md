# Product Requirements Document

**Product:** OPSMIND — Decision-to-Outcome Intelligence  
**Version:** 0.1  
**Status:** Draft for community review

## 1. Vision

OPSMIND is an open-source operational intelligence layer connecting business objectives, decisions, commitments, execution, dependencies, evidence, risks, and measured outcomes.

It complements ERP, CRM, project management, and workflow tools rather than replacing them.

## 2. Problem

Organizational context is fragmented across meetings, email, documents, spreadsheets, and specialist systems. Teams struggle to preserve decision rationale, trace execution to decisions, identify cross-team blockers, explain risk, and compare intended outcomes with actual results.

## 3. Users

- Executives and operations leaders: inspect status, risk, and outcomes.
- Department managers: coordinate commitments and dependencies.
- Program owners: maintain execution evidence.
- Analysts and auditors: trace history and provenance.
- Integrators and developers: connect external systems.

## 4. Product principles

1. Evidence-first: claims link to inspectable source records.
2. Decision-centric: decisions and rationale are first-class records.
3. Accountability-aware: ownership is explicit and time-bounded.
4. Outcome-driven: work is linked to measurable results.
5. Explainable: alerts expose rules and inputs.
6. Human-in-control: no autonomous approvals or high-impact personnel decisions.
7. Secure-by-default: tenant isolation, least privilege, and auditability.

## 5. MVP scope

### P0
- Organizations, users, memberships, roles, departments.
- Decision Ledger with revisions and rationale.
- Commitments and tasks with owners and due dates.
- Evidence metadata and controlled references.
- Typed relationships between domain records.
- Task dependencies.
- Deterministic, explainable risk rules.
- Basic operational dashboard.
- Audit trail.
- Versioned REST API.

### P1
- Outcome and KPI tracking.
- CSV import/export and webhooks.
- Configurable risk rules.
- Dependency analytics.
- OIDC/SSO.

### P2
- Permission-aware evidence-grounded AI.
- Decision impact analysis.
- Predictive models after sufficient high-quality data.
- Organizational learning.

## 6. Non-goals

- Replacing ERP, CRM, HRIS, or project tools.
- Autonomous approvals or budget allocation.
- Employee scoring or automated personnel decisions.
- Causal claims based only on correlation or temporal proximity.
- Mandatory dependency on a paid AI provider.

## 7. Core user journeys

### Record a decision
Create a decision, state objective and rationale, attach evidence, identify owner and approver, and create commitments.

### Trace an outcome
Open an outcome and traverse linked tasks, commitments, decisions, and evidence.

### Inspect a risk
See the triggered rule, input records, timestamps, limitations, and human next steps.

### Resolve a dependency
Inspect the upstream blocker, owner, status, and related decision.

## 8. Acceptance criteria

- A decision can be traced to its revisions, commitments, tasks, and evidence.
- A risk alert identifies the exact rule and source records that triggered it.
- Tenant isolation is verified by automated tests.
- Local demo setup is documented and repeatable.
- Three end-to-end synthetic examples are available.
- API authorization is enforced server-side.

## 9. Open questions

- Which source integrations are essential first?
- How should decision reversals and superseding decisions work?
- Which graph queries need optimization?
- What governance is needed for confidential decisions?
