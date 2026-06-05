"""
check_roster.py — validate a staff roster CSV for missing or malformed entries.

Usage:
    python check_roster.py <roster.csv>

Expected CSV columns:
    staff_id, name, department, role, shift_start, shift_end
"""

import csv
import sys
from datetime import datetime

REQUIRED_COLUMNS = {"staff_id", "name", "department", "role", "shift_start", "shift_end"}
TIME_FORMAT = "%H:%M"


def validate_roster(path: str) -> list[str]:
    errors = []

    with open(path, newline="", encoding="utf-8") as f:
        reader = csv.DictReader(f)

        if not REQUIRED_COLUMNS.issubset(set(reader.fieldnames or [])):
            missing = REQUIRED_COLUMNS - set(reader.fieldnames or [])
            return [f"Missing columns: {', '.join(sorted(missing))}"]

        for i, row in enumerate(reader, start=2):  # row 1 is the header
            if not row["staff_id"].strip():
                errors.append(f"Row {i}: missing staff_id")
            if not row["name"].strip():
                errors.append(f"Row {i}: missing name")
            for col in ("shift_start", "shift_end"):
                try:
                    datetime.strptime(row[col].strip(), TIME_FORMAT)
                except ValueError:
                    errors.append(f"Row {i}: invalid {col} '{row[col]}' (expected HH:MM)")

    return errors


def main():
    if len(sys.argv) != 2:
        print("Usage: python check_roster.py <roster.csv>")
        sys.exit(1)

    path = sys.argv[1]
    errors = validate_roster(path)

    if errors:
        print(f"Found {len(errors)} issue(s):")
        for e in errors:
            print(f"  - {e}")
        sys.exit(1)
    else:
        print("Roster looks good.")


if __name__ == "__main__":
    main()
