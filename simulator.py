#!/usr/bin/env python3
"""
Simulated sensor firmware monitor.
Reads synthetic CSV sensor samples and applies threshold state logic.
No physical sensor or hardware is accessed.
"""
import argparse
import csv
import sys
from pathlib import Path

REQUIRED_FIELDS = ["sample_id", "timestamp", "sensor", "value", "threshold", "status"]
ALLOWED_SENSORS = {"voltage", "current", "temperature"}

class InputValidationError(ValueError):
    """Raised when input data does not meet documented constraints."""

def simulate_record(row, line_number):
    missing = [field for field in REQUIRED_FIELDS if row.get(field) in (None, "")]
    if missing:
        raise InputValidationError(
            f"Line {line_number}: missing required field(s): {', '.join(missing)}"
        )

    sensor = row["sensor"].strip().lower()
    if sensor not in ALLOWED_SENSORS:
        raise InputValidationError(
            f"Line {line_number}: unsupported sensor '{row['sensor']}'. "
            f"Allowed: {', '.join(sorted(ALLOWED_SENSORS))}"
        )

    try:
        value = float(row["value"])
        threshold = float(row["threshold"])
    except ValueError:
        raise InputValidationError(
            f"Line {line_number}: value and threshold must be numeric"
        )

    if value < 0 or threshold < 0:
        raise InputValidationError(
            f"Line {line_number}: value and threshold must be non-negative"
        )

    # Threshold rule: readings strictly greater than the threshold are ALERT.
    # Readings equal to or below the threshold are NORMAL.
    threshold_state = "ALERT" if value > threshold else "NORMAL"

    result = dict(row)
    result["simulated_read"] = f"{value:g}"
    result["threshold_state"] = threshold_state
    return result

def process_file(input_path, output_path):
    input_path = Path(input_path)
    output_path = Path(output_path)

    if not input_path.exists():
        raise FileNotFoundError(f"Input file not found: {input_path}")

    with input_path.open("r", newline="", encoding="utf-8-sig") as source:
        reader = csv.DictReader(source)
        if not reader.fieldnames:
            raise InputValidationError("Input CSV is empty or has no header")
        missing_columns = [f for f in REQUIRED_FIELDS if f not in reader.fieldnames]
        if missing_columns:
            raise InputValidationError(
                "Input CSV is missing required column(s): " + ", ".join(missing_columns)
            )

        rows = []
        for line_number, row in enumerate(reader, start=2):
            rows.append(simulate_record(row, line_number))

    if not rows:
        raise InputValidationError("Input CSV contains a header but no data records")

    output_fields = REQUIRED_FIELDS + ["simulated_read", "threshold_state"]
    output_path.parent.mkdir(parents=True, exist_ok=True)
    with output_path.open("w", newline="", encoding="utf-8") as target:
        writer = csv.DictWriter(target, fieldnames=output_fields)
        writer.writeheader()
        writer.writerows(rows)

    return len(rows)

def main():
    parser = argparse.ArgumentParser(description="Run the simulated sensor firmware monitor.")
    parser.add_argument("--input", default="practice-data.csv", help="Input CSV path")
    parser.add_argument("--output", default="simulated-output.csv", help="Output CSV path")
    args = parser.parse_args()

    try:
        count = process_file(args.input, args.output)
    except (OSError, InputValidationError) as exc:
        print(f"ERROR: {exc}", file=sys.stderr)
        return 1

    print(f"SUCCESS: processed {count} record(s)")
    print(f"Output written to: {args.output}")
    return 0

if __name__ == "__main__":
    raise SystemExit(main())
