# Workflow Report — SWYNEX Task 1: Design Candidate Workflow

## Objective
Map the supplied application states and reviewer permissions for a fictional recruitment-portal practice dataset.

## Input
`practice-data.csv` contains 24 synthetic records with five fields: application_id, role, status, submitted_date, reviewer_role. The supplied data dictionary identifies application_id as a synthetic identifier to preserve as text and labels the other fields.

## Workflow
The application state is modeled as pending, open, and closed. A recruiter may move pending to open, pending to closed, or open to closed. A viewer is read-only. Closed is treated as terminal.

## Data handling
All source rows and source values are preserved. `role` values owner, agent, and requester are retained as supplied and not assigned extra meaning because the dictionary does not define their permissions.

## Validation evidence
Three cases are included:
1. Normal supplied data — checks required fields, unique IDs, and known role/status/reviewer values.
2. Missing/empty input — a clearly labeled synthetic row with blank submitted_date should be rejected.
3. Constraint violation — a synthetic row with unknown_role should be rejected.

Expected and observed outcomes are recorded in `validation_results.csv`.

## Assumptions and limitations
The transition rules are design assumptions, not rules explicitly supplied by the data dictionary. Submitted-date values are example labels rather than ISO date/time values, so the workflow preserves them as text and checks only that they are present. The source does not contain interview, offer, or joining states. No real candidate information or production systems are used.
