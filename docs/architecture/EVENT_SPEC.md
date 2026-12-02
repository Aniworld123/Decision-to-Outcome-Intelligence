# Event Specification

OPSMIND events should use a CloudEvents-compatible envelope with added organization and causality context.

## Example

```json
{
  "specversion": "1.0",
  "id": "evt_123",
  "source": "opsmind/decision-service",
  "type": "com.opsmind.decision.approved.v1",
  "subject": "decision/dec_123",
  "time": "2026-12-02T03:00:00Z",
  "datacontenttype": "application/json",
  "orgid": "org_123",
  "actorid": "user_123",
  "correlationid": "corr_123",
  "causationid": "evt_previous",
  "data": {
    "decision_id": "dec_123",
    "revision": 2,
    "approver_id": "user_456",
    "evidence_ids": ["ev_1"]
  }
}
```

## Initial event types

- decision.created.v1
- decision.revised.v1
- decision.approved.v1
- decision.rejected.v1
- decision.superseded.v1
- commitment.created.v1
- task.assigned.v1
- task.started.v1
- task.blocked.v1
- task.completed.v1
- dependency.created.v1
- evidence.registered.v1
- risk.detected.v1
- risk.acknowledged.v1
- risk.resolved.v1
- outcome.recorded.v1

## Rules

- Event IDs are unique.
- Consumers are idempotent.
- Event time and record time are distinct.
- Payloads are schema-versioned.
- Avoid unnecessary personal or sensitive content.
- Publish only after transaction commit; use an outbox.
- Corrections create new events.
- Every consumer enforces tenant authorization.
