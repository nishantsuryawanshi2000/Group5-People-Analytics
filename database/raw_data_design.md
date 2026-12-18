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

## 6. Proposed Group 6 – External Recruiting Data

Based on the current Group 6 API contract, the following data entities may be required for raw ingestion:

### Proposed raw tables

| Table | Purpose |
|---|---|
| raw.group6_suppliers | Store supplier information |
| raw.group6_framework_contracts | Store framework contract information |
| raw.group6_contract_versions | Store contract versions and statuses |
| raw.group6_contract_rates | Store rates associated with contract versions |
| raw.group6_audit_log | Store audit-log entries for tracking changes |
| raw.group6_role_catalogue | Store role categories, roles and seniority levels |

### Ingestion approach
- Preserve the original API response in JSONB payload fields.
- Retain the source identifiers provided by Group 6.
- Record ingestion timestamps.
- Use the audit-log ID to support incremental data retrieval.
- Avoid duplicate processing of records.
- Keep the raw data unchanged for future transformation.

### Pending clarifications
- Confirm the final API contract and available server URL.
- Confirm read permissions for the audit-log endpoint.
- Clarify expert ID mapping between Group 6 and Group 2.
- Confirm how expert-selection events will be communicated to Group 2.
- Confirm whether historical contract versions must be retained.

**Note:** This is a proposed design, not a final database implementation. Final table structures will depend on the confirmed API contract.

