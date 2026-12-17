# Raw Data Ingestion Design – Group 5

## 1. Purpose
The raw schema will store incoming data from the other project groups before transformation and cleaning.

## 2. Source Groups
- Group 1 – Source data (API contract to be confirmed)
- Group 2 – Onboarding events
- Group 4 – Training completion data
- Group 6 – External recruiting data
- Group 7 – Additional source data (to be confirmed)

## 3. Proposed Ingestion Principles
- Preserve the original incoming payload.
- Record the source group.
- Record the ingestion timestamp.
- Store source event IDs where available.
- Avoid storing unnecessary personal information.
- Prevent duplicate event processing.
- Keep raw data separate from cleaned staging data.

## 4. Proposed Metadata Fields
- ingestion_id
- source_group
- source_event_id
- event_type
- received_at
- payload
- schema_version

## 5. Pending Decisions
- Confirm final API contracts.
- Confirm event identifiers.
- Confirm payload formats.
- Agree on historical data requirements.
