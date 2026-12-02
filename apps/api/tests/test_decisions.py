from fastapi.testclient import TestClient
from sqlalchemy import create_engine
from sqlalchemy.orm import sessionmaker
from sqlalchemy.pool import StaticPool

from app.db import Base, get_db
from app.main import app
from app.settings import settings


def test_decision_lifecycle():
    engine = create_engine(
        "sqlite://",
        connect_args={"check_same_thread": False},
        poolclass=StaticPool,
    )
    TestingSessionLocal = sessionmaker(bind=engine, autoflush=False, autocommit=False)
    Base.metadata.create_all(bind=engine)

    def override_get_db():
        db = TestingSessionLocal()
        try:
            yield db
        finally:
            db.close()

    app.dependency_overrides[get_db] = override_get_db
    previous_auto_create = settings.auto_create_schema
    settings.auto_create_schema = False

    try:
        with TestClient(app) as client:
            response = client.post("/api/v1/decisions", json={
                "title": "Launch distributor campaign",
                "rationale": "Increase qualified project leads in the target region.",
                "expected_outcome": "Generate 100 qualified leads.",
                "owner_name": "Marketing Lead",
                "department": "Marketing",
            })
            assert response.status_code == 201, response.text
            decision = response.json()
            decision_id = decision["id"]
            assert decision["current_revision"] == 1
            assert len(decision["revisions"]) == 1

            evidence_response = client.post(
                f"/api/v1/decisions/{decision_id}/evidence",
                json={"title": "Approved campaign brief", "evidence_type": "document"},
            )
            assert evidence_response.status_code == 201

            commitment_response = client.post(
                f"/api/v1/decisions/{decision_id}/commitments",
                json={"title": "Prepare campaign assets", "owner_name": "Content Team"},
            )
            assert commitment_response.status_code == 201

            update_response = client.patch(
                f"/api/v1/decisions/{decision_id}",
                json={"status": "approved", "changed_by": "Executive Sponsor", "change_note": "Approved at review"},
            )
            assert update_response.status_code == 200, update_response.text
            updated = update_response.json()
            assert updated["status"] == "approved"
            assert updated["current_revision"] == 2
            assert len(updated["revisions"]) == 2
            assert len(updated["evidence_items"]) == 1
            assert len(updated["commitments"]) == 1

            list_response = client.get("/api/v1/decisions?page=1&page_size=10")
            assert list_response.status_code == 200
            assert list_response.json()["total"] == 1

            missing_response = client.get("/api/v1/decisions/not-a-real-id")
            assert missing_response.status_code == 404
    finally:
        settings.auto_create_schema = previous_auto_create
        app.dependency_overrides.clear()
        engine.dispose()
