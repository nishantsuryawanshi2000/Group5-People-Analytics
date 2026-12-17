
from app.ingestion.onboarding import insert_onboarding_event


def test_insert_onboarding_event():
    event = {
        "eventId": "660e8400-e29b-41d4-a716-446655440000",
        "eventType": "CaseCreated",
        "version": 1,
        "pseudonymousEmployeeId": "EMP-002",
        "department": "HR",
        "occurredAt": "2026-12-18T10:00:00Z"
    }

    insert_onboarding_event(event)



def test_duplicate_onboarding_event_is_not_inserted():
    from sqlalchemy import text
    from app.database import engine

    event = {
        "eventId": "770e8400-e29b-41d4-a716-446655440000",
        "eventType": "CaseCreated",
        "version": 1,
        "pseudonymousEmployeeId": "EMP-003",
        "department": "IT",
        "occurredAt": "2026-12-18T10:00:00Z"
    }

    insert_onboarding_event(event)
    insert_onboarding_event(event)

    with engine.connect() as connection:
        count = connection.execute(
            text("""
                SELECT COUNT(*)
                FROM raw.onboarding_events
                WHERE source_event_id = :event_id
            """),
            {"event_id": event["eventId"]}
        ).scalar()

    assert count == 1
