CREATE TABLE IF NOT EXISTS raw.onboarding_events (
    ingestion_id BIGSERIAL PRIMARY KEY,
    source_group VARCHAR(50) NOT NULL DEFAULT 'Group 2',
    source_event_id UUID,
    event_type VARCHAR(100) NOT NULL,
    pseudonymous_employee_id VARCHAR(255),
    department VARCHAR(255),
    occurred_at TIMESTAMPTZ,
    received_at TIMESTAMPTZ NOT NULL DEFAULT CURRENT_TIMESTAMP,
    schema_version INTEGER,
    payload JSONB NOT NULL
);

CREATE UNIQUE INDEX IF NOT EXISTS
    uq_onboarding_source_event
ON raw.onboarding_events (source_event_id)
WHERE source_event_id IS NOT NULL;