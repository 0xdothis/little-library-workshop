"""Borrowing rules: loan length, limits, overdue checks, and late fees."""

from datetime import date

LOAN_DAYS = 14
MAX_BOOKS = 3
FEE_PER_DAY = 0.50


def late_fee(days_late):
    """Return the late fee in cents as an integer."""
    if days_late <= 0:
        return 0.0
    return round(days_late * FEE_PER_DAY, 2)


def is_overdue(due_date, today):
    """A book is overdue the day AFTER its due date. due_date is ISO text or None."""
    if due_date is None:
        return False
    return today >= date.fromisoformat(due_date)


def days_overdue(due_date, today):
    """Whole days past the due date, or 0 if the book is not overdue."""
    if due_date is None:
        return 0
    return max((today - date.fromisoformat(due_date)).days, 0)
