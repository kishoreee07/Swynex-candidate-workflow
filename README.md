# Candidate Workflow — SWYNEX Task 1

## Goal
Design a small application workflow and state-transition permission map using the supplied fictional `practice-data.csv`.

## Deliverables
- `workflow_diagram.png` — state and permission flow
- `workflow_schema.json` — states, transitions, role permissions, values and assumptions
- `original_to_output.csv` — mapping from supplied input fields to handling
- `validation_results.csv` — 3 validation cases with expected/observed outcomes and evidence
- `validate_data.py` — reproducible validator for the supplied CSV
- `workflow_report.md` — concise report

## Source input and observed values
The input has 24 rows and these columns: `application_id`, `role`, `status`, `submitted_date`, `reviewer_role`.
Observed values:
- role: `owner`, `agent`, `requester`
- status: `pending`, `open`, `closed`
- reviewer_role: `recruiter`, `viewer`

The data dictionary says application_id is a synthetic identifier and should be preserved as text. The data is fictional practice input.

## Workflow / permissions
- `pending -> open`: recruiter only
- `pending -> closed`: recruiter only
- `open -> closed`: recruiter only
- `closed` is terminal in this workflow
- `viewer`: view-only; no state changes

These transition permissions are explicit project assumptions because the supplied files provide reviewer-role labels and status values, but do not specify a transition policy. The `role` values owner/agent/requester are preserved as fictional practice values; the source does not define permissions for them.

## Validation
Run:
```bash
python validate_data.py practice-data.csv
```
The validator checks required fields, unique application IDs, and values against the observed role/status/reviewer-role sets. The date field is checked for presence only because the supplied values are labels such as `Submitted Date 1`, not actual ISO timestamps.

## Reproduction
1. Keep `practice-data.csv` in the project folder.
2. Use Python 3 with pandas installed.
3. Run the validator command above.
4. Review `validation_results.csv` and the workflow diagram.

## Limitations
- No real candidate personal data, credentials, or production accounts are used.
- Candidate-specific stages such as interview, offer, or joining are not included because they are not represented in the supplied data.
- This is a simulated workflow design, not a live recruitment portal or API.
