
from sqlalchemy import text
from app.database import engine


def insert_onboarding_event(event: dict):
    query = text("""
        INSERT INTO raw.onboarding_events (
            source_event_id,
            event_type,
            pseudonymous_employee_id,
            department,
            occurred_at,
            schema_version,
            payload
        )
        VALUES (
            :source_event_id,
            :event_type,
            :employee_id,
            :department,
            :occurred_at,
            :schema_version,
            :payload
        )
        ON CONFLICT (source_event_id)
        WHERE source_event_id IS NOT NULL
        DO NOTHING
    """)

    with engine.begin() as connection:
        connection.execute(query, {
            "source_event_id": event["eventId"],
            "event_type": event["eventType"],
            "employee_id": event["pseudonymousEmployeeId"],
            "department": event["department"],
            "occurred_at": event["occurredAt"],
            "schema_version": event["version"],
            "payload": __import__("json").dumps(event)
        })
