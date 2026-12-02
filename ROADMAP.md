# Roadmap

This is a proposed roadmap, not a delivery guarantee. Checked items reflect code or documentation already present on `main`; they do not imply production readiness.

## Foundation
- [x] Establish product and architecture direction
- [x] Define MVP boundaries
- [x] Add API and web service foundations
- [x] Add repository illustration
- [x] Add automated project, API-test, and web-build workflows
- [ ] Confirm project naming and trademark clearance
- [ ] Add versioned database migrations

## Decision Ledger — first vertical slice
- [x] Create, list, read, and update decisions through the API
- [x] Preserve decision revision snapshots
- [x] Register evidence metadata against a decision
- [x] Create owner-assigned commitments against a decision
- [x] Record basic audit entries for decision, evidence, and commitment changes
- [x] Add a local web workspace to create and inspect decisions
- [ ] Add decision approval workflow and explicit approver identity
- [ ] Add authenticated users, roles, and object-level permissions
- [ ] Add organization and tenant isolation
- [ ] Add evidence file storage, checksums, and access controls

## Operational graph
- [ ] Typed relationships across business entities
- [ ] Dependency model and cycle validation
- [ ] Relationship explorer
- [ ] Explainable risk engine
- [ ] Risk dashboard

## Integration and outcomes
- [ ] Versioned integration contracts
- [ ] CSV import/export
- [ ] Webhooks and transactional outbox
- [ ] Outcome and KPI tracking
- [ ] Example integrations

## Evidence-grounded AI
- [ ] Provider abstraction
- [ ] Permission-aware retrieval
- [ ] Citation-backed answers
- [ ] Evaluation set and hallucination tests
- [ ] Human review workflow

## Public release
- [ ] Security review and tenant isolation tests
- [ ] Backup/restore documentation
- [ ] Installation and upgrade guide
- [ ] Synthetic demo dataset
- [ ] Release notes and v1.0 criteria
