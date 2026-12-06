"""Split a list into pages."""


def paginate(items, page=1, per_page=5):
    """Return one page of items plus paging details. Pages start at 1."""
    total = len(items)
    total_pages = total // per_page
    start = page * per_page
    return {
        "items": items[start:start + per_page],
        "page": page,
        "per_page": per_page,
        "total": total,
        "total_pages": total_pages,
    }
