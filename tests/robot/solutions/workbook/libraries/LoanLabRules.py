"""Workbook 6.1 — an independent "oracle" for LoanLab rules, written in Python (handbook chapter 19).

Why Python here: money and dates are easy to get subtly wrong in Robot syntax. Decimal avoids float errors
(0.1 + 0.2 != 0.3) and datetime knows weekdays. The keywords compute the EXPECTED result from the
requirement text, independently of the application code, and the tests compare it with the API.

Rules (practice-app/REQUIREMENTS-LOANLAB.md, a fictional training domain — not a real bank's rules):
  LL-PAY-06  minimum payment = the smaller of 500.00 and the outstanding balance
  LL-EOD-01  business days are Monday–Friday, no holiday calendar
  LL-EOD-04  settlement date = next business day after the payment's business date (Friday → Monday)
"""
from __future__ import annotations

from datetime import date, timedelta
from decimal import ROUND_HALF_UP, Decimal

from robot.api import logger
from robot.api.deco import keyword, library

MIN_PAYMENT = Decimal("500.00")
CENT = Decimal("0.01")


@library(scope="GLOBAL", auto_keywords=False)
class LoanLabRules:
    """Keywords get typed arguments: Robot converts "499.99" to Decimal and "2026-01-09" to date for us."""

    ROBOT_LIBRARY_VERSION = "1.0"

    @keyword("Expected Minimum Payment")
    def expected_minimum_payment(self, outstanding: Decimal) -> Decimal:
        """Returns min(500.00, outstanding), rounded to satang. Example: ``Expected Minimum Payment    300``"""
        if outstanding <= 0:
            raise AssertionError(f"Outstanding must be > 0 to have a minimum payment, got {outstanding}")
        result = min(MIN_PAYMENT, outstanding).quantize(CENT, rounding=ROUND_HALF_UP)
        logger.info(f"LL-PAY-06: min(500.00, {outstanding}) = {result}")
        return result

    @keyword("Expected Payment Decision")
    def expected_payment_decision(self, outstanding: Decimal, amount: Decimal,
                                  account_status: str = "ACTIVE", loan_status: str = "ACTIVE") -> str:
        """Returns the expected result code in the order of LL-PAY-11:
        ACCOUNT_NOT_ACTIVE, LOAN_CLOSED, OVERPAYMENT, BELOW_MINIMUM, else ACTIVE or CLOSED (after payment)."""
        if account_status != "ACTIVE":
            return "ACCOUNT_NOT_ACTIVE"
        if loan_status != "ACTIVE":
            return "LOAN_CLOSED"
        if amount > outstanding:
            return "OVERPAYMENT"
        if amount < self.expected_minimum_payment(outstanding):
            return "BELOW_MINIMUM"
        return "CLOSED" if amount == outstanding else "ACTIVE"

    @keyword("Next Business Day")
    def next_business_day(self, day: date) -> str:
        """Next Monday–Friday after ``day`` (LL-EOD-01, LL-EOD-04). Returns ISO text, e.g. 2026-01-12."""
        nxt = day + timedelta(days=1)
        while nxt.weekday() >= 5:  # 5 = Saturday, 6 = Sunday
            nxt += timedelta(days=1)
        logger.info(f"{day:%a %Y-%m-%d} -> {nxt:%a %Y-%m-%d}")
        return nxt.isoformat()
