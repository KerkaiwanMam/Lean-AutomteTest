"""Workbook 4.1 — check a test-data CSV before any test runs (handbook chapter 10).

Why a Python keyword: reading the file with csv.DictReader handles quoting and embedded commas
correctly, and gives each row as a dict keyed by column name — splitting lines on "," by hand does not.
"""
from __future__ import annotations

import csv
from decimal import Decimal, InvalidOperation
from pathlib import Path

from robot.api import logger
from robot.api.deco import keyword, library

REQUIRED = ["*** Test Cases ***", "${account_status}", "${loan_state}", "${outstanding}", "${amount}",
            "${expected_status}", "${expected_result}", "${run_on}"]
ACCOUNT_STATUSES = {"PENDING", "ACTIVE", "FROZEN", "CLOSED"}
LOAN_STATES = {"ACTIVE", "CLOSED"}
RUN_ON = {"all", "full"}


@library(scope="GLOBAL", auto_keywords=False)
class WorkbookData:

    @keyword("Payment Rules File Should Be Valid")
    def payment_rules_file_should_be_valid(self, path: str) -> int:
        """Fails with EVERY problem found (row number + column + value), not only the first one,
        so the person who edits the CSV fixes it in one round. Returns the number of rows."""
        file = Path(path)
        if not file.is_file():
            raise AssertionError(f"Test data file not found: {file.resolve()} — check the path in the suite settings.")
        with file.open(encoding="utf-8", newline="") as handle:
            reader = csv.DictReader(handle)
            missing = [c for c in REQUIRED if c not in (reader.fieldnames or [])]
            if missing:
                raise AssertionError(f"{file.name}: missing column(s) {missing}. Header found: {reader.fieldnames}")
            problems, names, count = [], set(), 0
            for line, row in enumerate(reader, start=2):
                count += 1
                name = row["*** Test Cases ***"].strip()
                if not name:
                    problems.append(f"line {line}: empty test name")
                elif name in names:
                    problems.append(f"line {line}: duplicate test name '{name}'")
                names.add(name)
                self._one_of(problems, line, row, "${account_status}", ACCOUNT_STATUSES)
                self._one_of(problems, line, row, "${loan_state}", LOAN_STATES)
                self._one_of(problems, line, row, "${run_on}", RUN_ON)
                for column in ("${outstanding}", "${amount}"):
                    self._money(problems, line, row, column)
                if row["${expected_status}"] not in {"201", "400", "404", "409"}:
                    problems.append(f"line {line}: ${{expected_status}} = '{row['${expected_status}']}' is not 201/400/404/409")
        if problems:
            raise AssertionError(f"{file.name} has {len(problems)} problem(s):\n" + "\n".join(problems))
        logger.info(f"{file.name}: {count} rows, all valid")
        return count

    @staticmethod
    def _one_of(problems, line, row, column, allowed):
        if row[column] not in allowed:
            problems.append(f"line {line}: {column} = '{row[column]}' is not one of {sorted(allowed)}")

    @staticmethod
    def _money(problems, line, row, column):
        try:
            value = Decimal(row[column])
        except InvalidOperation:
            problems.append(f"line {line}: {column} = '{row[column]}' is not a number")
            return
        if value <= 0 or value.as_tuple().exponent < -2:
            problems.append(f"line {line}: {column} = {value} must be > 0 with at most 2 decimals")
