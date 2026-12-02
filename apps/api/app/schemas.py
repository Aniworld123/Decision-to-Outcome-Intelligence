from datetime import datetime
from typing import Literal

from pydantic import BaseModel, ConfigDict, Field


DecisionStatus = Literal["draft", "proposed", "approved", "rejected", "superseded"]
EvidenceType = Literal["document", "email", "meeting", "url", "spreadsheet", "other"]
CommitmentStatus = Literal["open", "in_progress", "blocked", "completed", "cancelled"]


class ORMModel(BaseModel):
    model_config = ConfigDict(from_attributes=True)


class DecisionCreate(BaseModel):
    title: str = Field(min_length=3, max_length=200)
    summary: str | None = Field(default=None, max_length=5000)
    rationale: str = Field(min_length=3, max_length=10000)
    expected_outcome: str | None = Field(default=None, max_length=5000)
    status: DecisionStatus = "proposed"
    owner_name: str = Field(min_length=2, max_length=120)
    department: str | None = Field(default=None, max_length=120)
    decided_at: datetime | None = None
    created_by: str = Field(default="local-user", min_length=2, max_length=120)


class DecisionUpdate(BaseModel):
    title: str | None = Field(default=None, min_length=3, max_length=200)
    summary: str | None = Field(default=None, max_length=5000)
    rationale: str | None = Field(default=None, min_length=3, max_length=10000)
    expected_outcome: str | None = Field(default=None, max_length=5000)
    status: DecisionStatus | None = None
    owner_name: str | None = Field(default=None, min_length=2, max_length=120)
    department: str | None = Field(default=None, max_length=120)
    decided_at: datetime | None = None
    changed_by: str = Field(default="local-user", min_length=2, max_length=120)
    change_note: str | None = Field(default=None, max_length=2000)


class DecisionRevisionOut(ORMModel):
    id: str
    revision_number: int
    snapshot: dict
    change_note: str | None
    changed_by: str
    created_at: datetime


class EvidenceCreate(BaseModel):
    title: str = Field(min_length=2, max_length=200)
    evidence_type: EvidenceType = "document"
    source_uri: str | None = Field(default=None, max_length=1000)
    note: str | None = Field(default=None, max_length=5000)
    added_by: str = Field(default="local-user", min_length=2, max_length=120)


class EvidenceOut(ORMModel):
    id: str
    title: str
    evidence_type: str
    source_uri: str | None
    note: str | None
    added_by: str
    created_at: datetime


class CommitmentCreate(BaseModel):
    title: str = Field(min_length=3, max_length=200)
    description: str | None = Field(default=None, max_length=5000)
    owner_name: str = Field(min_length=2, max_length=120)
    department: str | None = Field(default=None, max_length=120)
    due_at: datetime | None = None


class CommitmentOut(ORMModel):
    id: str
    title: str
    description: str | None
    owner_name: str
    department: str | None
    due_at: datetime | None
    status: str
    created_at: datetime


class DecisionOut(ORMModel):
    id: str
    title: str
    summary: str | None
    rationale: str
    expected_outcome: str | None
    status: str
    owner_name: str
    department: str | None
    decided_at: datetime | None
    current_revision: int
    created_at: datetime
    updated_at: datetime


class DecisionDetail(DecisionOut):
    revisions: list[DecisionRevisionOut]
    evidence_items: list[EvidenceOut]
    commitments: list[CommitmentOut]


class DecisionList(BaseModel):
    items: list[DecisionOut]
    page: int
    page_size: int
    total: int
