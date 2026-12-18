-- Migration 004: Group 3 raw tables
-- Source: Group 3 Absence & Capacity API

CREATE TABLE IF NOT EXISTS raw.group3_teams (
    source_team_id INTEGER PRIMARY KEY,
    team_ref VARCHAR(100),
    team_name VARCHAR(100) NOT NULL,
    description TEXT,
    min_required_fte NUMERIC(10, 2) NOT NULL,
    team_lead_employee_id INTEGER,
    status VARCHAR(20) NOT NULL,

    source_group VARCHAR(20) NOT NULL DEFAULT 'GROUP_3',
    source_type VARCHAR(20) NOT NULL,
    batch_id BIGINT REFERENCES raw.ingestion_batches(batch_id),
    ingested_at TIMESTAMPTZ NOT NULL DEFAULT CURRENT_TIMESTAMP,
    payload JSONB NOT NULL,

    CHECK (source_group = 'GROUP_3'),
    CHECK (source_type IN ('SYNTHETIC', 'API')),
    CHECK (min_required_fte >= 0),
    CHECK (status IN ('ACTIVE', 'INACTIVE'))
);

CREATE TABLE IF NOT EXISTS raw.group3_employees (
    source_employee_id INTEGER PRIMARY KEY,
    employee_ref VARCHAR(50),
    source_team_id INTEGER REFERENCES raw.group3_teams(source_team_id),
    job_title VARCHAR(100),
    employment_type VARCHAR(50) NOT NULL,
    working_time_share NUMERIC(5, 4) NOT NULL,
    start_date DATE NOT NULL,
    end_date DATE,
    status VARCHAR(20) NOT NULL,

    source_group VARCHAR(20) NOT NULL DEFAULT 'GROUP_3',
    source_type VARCHAR(20) NOT NULL,
    batch_id BIGINT REFERENCES raw.ingestion_batches(batch_id),
    ingested_at TIMESTAMPTZ NOT NULL DEFAULT CURRENT_TIMESTAMP,
    payload JSONB NOT NULL,

    CHECK (source_group = 'GROUP_3'),
    CHECK (source_type IN ('SYNTHETIC', 'API')),
    CHECK (working_time_share > 0 AND working_time_share <= 1),
    CHECK (end_date IS NULL OR end_date >= start_date),
    CHECK (status IN ('ACTIVE', 'INACTIVE'))
);

CREATE INDEX IF NOT EXISTS idx_group3_employees_team
    ON raw.group3_employees(source_team_id);

CREATE INDEX IF NOT EXISTS idx_group3_teams_batch
    ON raw.group3_teams(batch_id);

CREATE INDEX IF NOT EXISTS idx_group3_employees_batch
    ON raw.group3_employees(batch_id);