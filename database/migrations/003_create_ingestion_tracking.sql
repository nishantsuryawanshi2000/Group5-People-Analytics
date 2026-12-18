
-- Migration 003: Shared ingestion tracking
-- Supports synthetic and API data from all six groups.

CREATE TABLE IF NOT EXISTS raw.ingestion_batches (
    batch_id BIGSERIAL PRIMARY KEY,
    source_group VARCHAR(20) NOT NULL,
    source_type VARCHAR(20) NOT NULL,
    status VARCHAR(20) NOT NULL DEFAULT 'RUNNING',
    started_at TIMESTAMPTZ NOT NULL DEFAULT CURRENT_TIMESTAMP,
    completed_at TIMESTAMPTZ,
    records_received INTEGER NOT NULL DEFAULT 0,
    records_inserted INTEGER NOT NULL DEFAULT 0,
    records_rejected INTEGER NOT NULL DEFAULT 0,
    error_message TEXT,

    CONSTRAINT chk_batch_source_group
        CHECK (source_group IN (
            'GROUP_1', 'GROUP_2', 'GROUP_3',
            'GROUP_4', 'GROUP_6', 'GROUP_7'
        )),

    CONSTRAINT chk_batch_source_type
        CHECK (source_type IN ('SYNTHETIC', 'API')),

    CONSTRAINT chk_batch_status
        CHECK (status IN (
            'RUNNING', 'COMPLETED', 'FAILED', 'PARTIAL'
        )),

    CONSTRAINT chk_batch_counts
        CHECK (
            records_received >= 0
            AND records_inserted >= 0
            AND records_rejected >= 0
        )
);

CREATE TABLE IF NOT EXISTS raw.processed_events (
    processed_event_id BIGSERIAL PRIMARY KEY,
    source_group VARCHAR(20) NOT NULL,
    source_type VARCHAR(20) NOT NULL,
    source_event_id VARCHAR(255) NOT NULL,
    event_type VARCHAR(100) NOT NULL,
    batch_id BIGINT NOT NULL,
    last_attempt_batch_id BIGINT,
    payload JSONB NOT NULL,
    processing_status VARCHAR(20) NOT NULL DEFAULT 'PENDING',
    attempt_count INTEGER NOT NULL DEFAULT 0,
    received_at TIMESTAMPTZ NOT NULL DEFAULT CURRENT_TIMESTAMP,
    last_attempt_at TIMESTAMPTZ,
    processed_at TIMESTAMPTZ,
    error_message TEXT,
    error_details JSONB,

    CONSTRAINT fk_processed_events_batch
        FOREIGN KEY (batch_id)
        REFERENCES raw.ingestion_batches(batch_id),

    CONSTRAINT fk_processed_events_last_batch
        FOREIGN KEY (last_attempt_batch_id)
        REFERENCES raw.ingestion_batches(batch_id),

    CONSTRAINT chk_event_source_group
        CHECK (source_group IN (
            'GROUP_1', 'GROUP_2', 'GROUP_3',
            'GROUP_4', 'GROUP_6', 'GROUP_7'
        )),

    CONSTRAINT chk_event_source_type
        CHECK (source_type IN ('SYNTHETIC', 'API')),

    CONSTRAINT chk_event_status
        CHECK (processing_status IN (
            'PENDING', 'PROCESSING', 'PROCESSED', 'FAILED'
        )),

    CONSTRAINT chk_event_attempt_count
        CHECK (attempt_count >= 0),

    CONSTRAINT uq_processed_source_event
        UNIQUE (source_group, source_type, source_event_id)
);

CREATE INDEX IF NOT EXISTS idx_ingestion_batches_source
    ON raw.ingestion_batches(source_group, source_type);

CREATE INDEX IF NOT EXISTS idx_processed_events_batch
    ON raw.processed_events(batch_id);

CREATE INDEX IF NOT EXISTS idx_processed_events_status
    ON raw.processed_events(processing_status);
