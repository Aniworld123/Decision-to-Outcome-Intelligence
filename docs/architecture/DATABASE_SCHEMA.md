# Database Schema — Logical Model

This is a proposed logical model, not a finalized migration.

## Conventions

- Primary keys: UUID.
- Tenant-owned rows carry organization_id.
- Timestamps are stored in UTC.
- Revision history is preserved.
- Tenant-consistent foreign keys are enforced by migrations and database constraints.

## Core entities

| Entity | Important fields |
|---|---|
| organizations | id, name, slug, created_at |
| users | id, email, display_name, status |
| memberships | id, organization_id, user_id, role_id |
| departments | id, organization_id, name, parent_department_id |
| roles | id, organization_id, name |
| permissions | id, key, description |
| objectives | id, organization_id, title, owner_user_id, status |
| decisions | id, organization_id, title, status, current_revision, owner_user_id |
| decision_revisions | id, organization_id, decision_id, revision_number, rationale, expected_outcome |
| commitments | id, organization_id, decision_id, owner_user_id, department_id, due_at, status |
| tasks | id, organization_id, commitment_id, owner_user_id, department_id, due_at, status |
| task_dependencies | id, organization_id, predecessor_task_id, successor_task_id, dependency_type |
| evidence | id, organization_id, source_system, source_uri, object_key, checksum_sha256, classification |
| relationships | id, organization_id, source_type, source_id, relationship_type, target_type, target_id |
| risks | id, organization_id, risk_type, severity, status, rule_id, detected_at |
| risk_observations | id, organization_id, risk_id, subject_type, subject_id, observed_value_json |
| outcomes | id, organization_id, objective_id, decision_id, metric_name, baseline_value, target_value, actual_value |
| business_events | id, organization_id, event_type, schema_version, actor_id, aggregate_type, aggregate_id, payload_json |
| outbox_events | id, organization_id, event_id, destination, status, attempt_count |
| audit_log | id, organization_id, actor_id, action, object_type, object_id, occurred_at |

## Integrity rules

1. Tenant-owned foreign keys must resolve within the same organization.
2. A task dependency cannot reference itself.
3. Dependency cycles are rejected or explicitly modeled.
4. Decision revision numbers are unique per decision.
5. Evidence download requires authorization.
6. Risk records retain triggering rule version and observations.
7. Business events are append-only to normal application roles.
8. Cross-tenant relationship edges are prohibited.
9. Retention and deletion behavior is explicit.
10. Sensitive fields are classified and protected.

## Graph strategy

Start with indexed relational joins and bounded recursive CTEs. Benchmark real traversal patterns before adopting a graph database.
