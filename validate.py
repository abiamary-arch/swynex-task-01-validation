#!/usr/bin/env python3
"""Validate the synthetic enabled-AND/reset truth table and listed edge cases."""
import csv
from pathlib import Path

ROOT = Path(__file__).resolve().parent


def binary(value, name):
    if value is None or str(value).strip() == "":
        raise ValueError(f"INVALID/ERROR: {name} is missing")
    try:
        number = int(value)
    except (TypeError, ValueError):
        raise ValueError(f"CONSTRAINT VIOLATION: {name} must be 0 or 1")
    if number not in (0, 1):
        raise ValueError(f"CONSTRAINT VIOLATION: {name} must be 0 or 1")
    return number


def evaluate(reset, enable, input_a, input_b):
    """Combinational output: reset is active-high and overrides enable."""
    r, en, a, b = (binary(v, n) for v, n in zip(
        (reset, enable, input_a, input_b), ("reset", "enable", "input_a", "input_b")
    ))
    return 0 if r else (en & a & b)


def practice_checks():
    with (ROOT / "practice-data.csv").open(newline="", encoding="utf-8-sig") as f:
        rows = list(csv.DictReader(f))
    results = []
    for row in rows:
        actual = evaluate(*(row[k] for k in ("reset", "enable", "input_a", "input_b")))
        expected = int(row["expected_output"])
        results.append((row["case_id"], actual == expected, f"expected {expected}, observed {actual}"))
    return results


def validation_checks():
    # Input tuples are the explicit synthetic vectors described by the template.
    scenarios = {
        "T01": ((0, 1, 1, 1), "1"),
        "T02": ((0, 1, 1, ""), "INVALID/ERROR"),
        "T03": ((0, 1, 2, 1), "CONSTRAINT VIOLATION"),
    }
    with (ROOT / "validation-cases.csv").open(newline="", encoding="utf-8-sig") as f:
        rows = list(csv.DictReader(f))
    results = []
    for row in rows:
        case_id = row["test_id"]
        vector, category = scenarios[case_id]
        try:
            observed = str(evaluate(*vector))
        except ValueError as exc:
            observed = str(exc).split(":", 1)[0]
        expected = row["expected"].split("(", 1)[0].strip()
        passed = observed == expected == category
        results.append((case_id, passed, f"expected {expected}, observed {observed}; vector={vector}"))
    return results


def main():
    checks = [("practice", *item) for item in practice_checks()]
    checks += [("validation", *item) for item in validation_checks()]
    for group, case_id, passed, details in checks:
        print(f"{group:10} {case_id}: {'PASS' if passed else 'FAIL'} - {details}")
    passed_count = sum(passed for _, _, passed, _ in checks)
    print(f"\n{passed_count}/{len(checks)} checks passed")
    raise SystemExit(0 if passed_count == len(checks) else 1)


if __name__ == "__main__":
    main()
