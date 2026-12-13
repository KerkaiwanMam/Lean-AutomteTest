"""Workbook 6.6 — solution: the order-case rules as plain Python.

Used as a Robot Framework library (one public function = one keyword), but it never imports robot,
so every rule can be unit-tested with `python -m unittest` (test_order_cases.py) in milliseconds.

The error messages match exercises/L6_csv_logic/order_cases_keywords.resource character for
character; parity.robot proves it. Functions starting with _ are not keywords.
"""
import csv
import io
from pathlib import Path

# The Test Case ID names the evidence folder: Windows forbids these characters in folder names
FORBIDDEN_ID_CHARS = '<>:"/\\|?*'
MIN_QUANTITY, MAX_QUANTITY = 1, 99


class DataFileError(AssertionError):
    """The data file is wrong. Robot shows the message as-is, without the class name in front."""

    ROBOT_SUPPRESS_NAME = True


def _as_robot_list(items) -> str:
    """How Robot prints a list variable inside a message: like Python's repr of a list.

    Checked by running the legacy keyword, not assumed: ${missing} became ['quantity'].
    """
    return str(list(items))


def read_csv_rows(csv_path: str) -> list:
    """Rows as dictionaries: BOM removed, every key and value trimmed, all-empty rows dropped."""
    path = Path(csv_path)
    if not path.is_file():
        raise DataFileError(
            f"Order case file not found: {csv_path} — check the path "
            "(a relative path starts at the folder robot was run from)"
        )
    content = path.read_text(encoding="utf-8-sig")
    rows = []
    for raw in csv.DictReader(io.StringIO(content)):
        row = {(k or "").strip(): (v or "").strip() for k, v in raw.items() if k}
        if any(row.values()):
            rows.append(row)
    return rows


def forbidden_id_chars(test_case_id: str) -> str:
    """Forbidden characters found in the ID, sorted and unique ("" = the ID is fine)."""
    return "".join(sorted({c for c in test_case_id if c in FORBIDDEN_ID_CHARS}))


def is_valid_quantity(text: str) -> bool:
    return text.isdigit() and MIN_QUANTITY <= int(text) <= MAX_QUANTITY


def read_order_cases(csv_path: str, columns: list, required: list) -> list:
    """Reads and checks the order cases. Raises DataFileError at the FIRST problem found."""
    rows = read_csv_rows(csv_path)
    if not rows:
        raise DataFileError(f"{csv_path} has a header but no data rows — add at least one row under the header")
    missing = [c for c in columns if c not in rows[0]]
    if missing:
        raise DataFileError(
            f"{csv_path} is missing column(s): {_as_robot_list(missing)} — "
            f"the header must contain: {_as_robot_list(columns)}"
        )
    seen = {}
    for index, row in enumerate(rows):
        # Kept from the legacy keyword on purpose: counts rows AFTER blank rows were dropped,
        # so a blank row above the problem makes the number too small. Parity first, fix second.
        line = index + 2
        for column in required:
            if row[column] == "":
                raise DataFileError(f'Line {line} of {csv_path}: "{column}" is required but empty')
        test_case_id = row["Test Case ID"]
        bad = forbidden_id_chars(test_case_id)
        if bad:
            raise DataFileError(
                f'Line {line} of {csv_path}: Test Case ID "{test_case_id}" contains {bad} — '
                "it names the evidence folder, so use letters, digits, space, - and _ only"
            )
        if test_case_id in seen:
            raise DataFileError(
                f'Test Case ID "{test_case_id}" appears twice in {csv_path} '
                f"(lines {seen[test_case_id]} and {line}) — IDs must be unique"
            )
        seen[test_case_id] = line
        if not is_valid_quantity(row["quantity"]):
            raise DataFileError(
                f'Line {line} of {csv_path}: quantity "{row["quantity"]}" must be a whole number '
                f"from {MIN_QUANTITY} to {MAX_QUANTITY}"
            )
    return rows


def split_ids(ids: str) -> list:
    """ "TC-01; TC-03;" -> ["TC-01", "TC-03"] """
    return [i.strip() for i in (ids or "").split(";") if i.strip()]


def select_order_cases(cases: list, ids: str = "") -> list:
    """Cases whose ID is in ids, in FILE order. Empty ids = all. Unknown ID = error, never skipped."""
    wanted = split_ids(ids)
    if not wanted:
        return cases
    known = [c["Test Case ID"] for c in cases]
    unknown = [i for i in wanted if i not in known]
    if unknown:
        raise DataFileError(
            f"Test Case ID(s) not in the file: {_as_robot_list(unknown)} — available: {_as_robot_list(known)}"
        )
    return [c for c in cases if c["Test Case ID"] in wanted]
