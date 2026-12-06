"""Load the starter books and members from the data/ folder."""

import json
from datetime import date, timedelta
from pathlib import Path

DATA_DIR = Path(__file__).resolve().parent.parent / "data"


def _read(name):
    return json.loads((DATA_DIR / name).read_text(encoding="utf-8"))


def load_seed_data(today=None):
    """Return (books, members). Due dates are relative to today."""
    today = today or date.today()
    books = []
    for raw in _read("books.json"):
        borrower = raw.get("checked_out_by")
        due = None
        if borrower is not None:
            due = (today + timedelta(days=raw["due_in_days"])).isoformat()
        books.append({
            "id": raw["id"],
            "title": raw["title"],
            "author": raw["author"],
            "year": raw["year"],
            "genre": raw["genre"],
            "available": borrower is None,
            "borrower": borrower,
            "due_date": due,
        })
    return books, _read("members.json")
