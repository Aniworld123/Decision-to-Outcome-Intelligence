from datetime import datetime, timezone

from fastapi import APIRouter, Depends, HTTPException, Query, status
from sqlalchemy import func, select
from sqlalchemy.orm import Session, selectinload

from app.db import get_db
from app.models import AuditLog, Commitment, Decision, DecisionRevision, Evidence
from app.schemas import (
    CommitmentCreate,
    CommitmentOut,
    DecisionCreate,
    DecisionDetail,
    DecisionList,
    DecisionOut,
    DecisionUpdate,
    EvidenceCreate,
    EvidenceOut,
)

router = APIRouter(prefix="/decisions", tags=["decision-ledger"])


def _snapshot(decision: Decision) -> dict:
    return {
        "title": decision.title,
        "summary": decision.summary,
        "rationale": decision.rationale,
        "expected_outcome": decision.expected_outcome,
        "status": decision.status,
        "owner_name": decision.owner_name,
        "department": decision.department,
        "decided_at": decision.decided_at.isoformat() if decision.decided_at else None,
    }


def _audit(db: Session, entity_type: str, entity_id: str, action: str, actor: str, details: dict) -> None:
    db.add(AuditLog(
        entity_type=entity_type,
        entity_id=entity_id,
        action=action,
        actor=actor,
        details=details,
    ))


def _get_decision(db: Session, decision_id: str) -> Decision:
    statement = (
        select(Decision)
        .options(
            selectinload(Decision.revisions),
            selectinload(Decision.evidence_items),
            selectinload(Decision.commitments),
        )
        .where(Decision.id == decision_id)
    )
    decision = db.scalar(statement)
    if decision is None:
        raise HTTPException(status_code=404, detail="Decision not found")
    return decision


@router.post("", response_model=DecisionDetail, status_code=status.HTTP_201_CREATED)
def create_decision(payload: DecisionCreate, db: Session = Depends(get_db)):
    decision = Decision(
        title=payload.title,
        summary=payload.summary,
        rationale=payload.rationale,
        expected_outcome=payload.expected_outcome,
        status=payload.status,
        owner_name=payload.owner_name,
        department=payload.department,
        decided_at=payload.decided_at,
        current_revision=1,
    )
    db.add(decision)
    db.flush()

    db.add(DecisionRevision(
        decision_id=decision.id,
        revision_number=1,
        snapshot=_snapshot(decision),
        change_note="Initial decision record",
        changed_by=payload.created_by,
    ))
    _audit(db, "decision", decision.id, "created", payload.created_by, {"revision": 1})
    db.commit()
    return _get_decision(db, decision.id)


@router.get("", response_model=DecisionList)
def list_decisions(
    status_filter: str | None = Query(default=None, alias="status"),
    department: str | None = Query(default=None, max_length=120),
    search: str | None = Query(default=None, max_length=200),
    page: int = Query(default=1, ge=1),
    page_size: int = Query(default=20, ge=1, le=100),
    db: Session = Depends(get_db),
):
    statement = select(Decision)
    count_statement = select(func.count()).select_from(Decision)

    if status_filter:
        statement = statement.where(Decision.status == status_filter)
        count_statement = count_statement.where(Decision.status == status_filter)
    if department:
        statement = statement.where(Decision.department == department)
        count_statement = count_statement.where(Decision.department == department)
    if search:
        pattern = f"%{search}%"
        condition = Decision.title.ilike(pattern) | Decision.rationale.ilike(pattern)
        statement = statement.where(condition)
        count_statement = count_statement.where(condition)

    total = db.scalar(count_statement) or 0
    items = db.scalars(
        statement.order_by(Decision.updated_at.desc())
        .offset((page - 1) * page_size)
        .limit(page_size)
    ).all()
    return DecisionList(items=items, page=page, page_size=page_size, total=total)


@router.get("/{decision_id}", response_model=DecisionDetail)
def get_decision(decision_id: str, db: Session = Depends(get_db)):
    return _get_decision(db, decision_id)


@router.patch("/{decision_id}", response_model=DecisionDetail)
def update_decision(decision_id: str, payload: DecisionUpdate, db: Session = Depends(get_db)):
    decision = db.get(Decision, decision_id)
    if decision is None:
        raise HTTPException(status_code=404, detail="Decision not found")

    values = payload.model_dump(exclude_unset=True)
    changed_by = values.pop("changed_by", "local-user")
    change_note = values.pop("change_note", None)
    if not values:
        raise HTTPException(status_code=400, detail="No decision fields supplied")

    before = _snapshot(decision)
    for key, value in values.items():
        setattr(decision, key, value)
    decision.current_revision += 1
    decision.updated_at = datetime.now(timezone.utc)

    db.add(DecisionRevision(
        decision_id=decision.id,
        revision_number=decision.current_revision,
        snapshot=_snapshot(decision),
        change_note=change_note or "Decision updated",
        changed_by=changed_by,
    ))
    _audit(
        db, "decision", decision.id, "revised", changed_by,
        {"revision": decision.current_revision, "before": before, "after": _snapshot(decision)},
    )
    db.commit()
    return _get_decision(db, decision.id)


@router.post("/{decision_id}/evidence", response_model=EvidenceOut, status_code=status.HTTP_201_CREATED)
def add_evidence(decision_id: str, payload: EvidenceCreate, db: Session = Depends(get_db)):
    decision = db.get(Decision, decision_id)
    if decision is None:
        raise HTTPException(status_code=404, detail="Decision not found")

    evidence = Evidence(
        decision_id=decision.id,
        title=payload.title,
        evidence_type=payload.evidence_type,
        source_uri=payload.source_uri,
        note=payload.note,
        added_by=payload.added_by,
    )
    db.add(evidence)
    db.flush()
    _audit(db, "evidence", evidence.id, "registered", payload.added_by, {"decision_id": decision.id})
    db.commit()
    db.refresh(evidence)
    return evidence


@router.post("/{decision_id}/commitments", response_model=CommitmentOut, status_code=status.HTTP_201_CREATED)
def add_commitment(decision_id: str, payload: CommitmentCreate, db: Session = Depends(get_db)):
    decision = db.get(Decision, decision_id)
    if decision is None:
        raise HTTPException(status_code=404, detail="Decision not found")

    commitment = Commitment(
        decision_id=decision.id,
        title=payload.title,
        description=payload.description,
        owner_name=payload.owner_name,
        department=payload.department,
        due_at=payload.due_at,
        status="open",
    )
    db.add(commitment)
    db.flush()
    _audit(db, "commitment", commitment.id, "created", "local-user", {"decision_id": decision.id})
    db.commit()
    db.refresh(commitment)
    return commitment
