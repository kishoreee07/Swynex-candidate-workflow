import sys
import pandas as pd

ALLOWED_ROLE = {"owner", "agent", "requester"}
ALLOWED_STATUS = {"pending", "open", "closed"}
ALLOWED_REVIEWER = {"recruiter", "viewer"}
REQUIRED = ["application_id", "role", "status", "submitted_date", "reviewer_role"]

def validate(path):
    df = pd.read_csv(path, dtype={"application_id": str})
    errors = []
    for col in REQUIRED:
        if col not in df.columns:
            errors.append(f"Missing column: {col}")
        elif df[col].isna().any() or df[col].astype(str).str.strip().eq("").any():
            errors.append(f"Blank or missing value in: {col}")
    if "application_id" in df and df["application_id"].duplicated().any():
        errors.append("application_id values must be unique")
    checks = [("role", ALLOWED_ROLE), ("status", ALLOWED_STATUS), ("reviewer_role", ALLOWED_REVIEWER)]
    for col, allowed in checks:
        if col in df:
            invalid = sorted(set(df[col].dropna()) - allowed)
            if invalid:
                errors.append(f"Invalid {col} value(s): {invalid}")
    if errors:
        print("VALIDATION FAILED")
        for error in errors: print("-", error)
        return 1
    print(f"VALIDATION PASSED: {len(df)} rows; required fields, unique IDs and allowed values checked.")
    print("Note: submitted_date is checked for presence only; practice values are labels, not ISO timestamps.")
    return 0

if __name__ == "__main__":
    sys.exit(validate(sys.argv[1] if len(sys.argv) > 1 else "practice-data.csv"))
