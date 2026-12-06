# API Reference

All endpoints live under `/api` and return JSON. Errors look like `{"error": "message"}`.

## Books

### `GET /api/books`

List books, one page at a time.

| Query parameter | Meaning |
|-----------------|---------|
| `q` | Search title and author (ignores upper/lower case) |
| `sort` | `title` (A to Z) or `year` (oldest first) |
| `available` | `true` or `false` |
| `page` | Page number, starting at 1 (default `1`) |
| `per_page` | Books per page, 1 to 50 (default `5`) |

```json
{
  "books": [{"id": 1, "title": "Pride and Prejudice", "author": "Jane Austen", "...": "..."}],
  "page": 1,
  "per_page": 5,
  "total": 12,
  "total_pages": 3
}
```

### `GET /api/books/<id>`

Return one book, or `404` if it does not exist.

```json
{
  "id": 6,
  "name": "Dracula",
  "author": "Bram Stoker",
  "year": 1897,
  "genre": "Horror",
  "available": true,
  "borrower": null,
  "due_date": null
}
```

### `POST /api/books`

Add a book. Body: `{"title": "...", "author": "...", "year": 1900, "genre": "..."}`.
Returns the new book with status `200 OK`.

## Checkouts

### `POST /api/books/<id>/borrow`

Check a book out. Body: `{"member_id": 4}`. The due date is set automatically.
Returns `404` if the book or member does not exist, and `409` if the member
has reached the borrowing limit.

### `POST /api/books/<id>/return`

Return a book. The response includes the late fee in dollars:

```json
{"book": {"id": 3, "available": true}, "late_fee": 1.5}
```

## Members

### `GET /api/members/<id>`

Return one member, or `404`.

### `POST /api/members`

Add a member. Body: `{"name": "...", "email": "..."}`. Returns `201 Created`.

## Reports

### `GET /api/overdue`

List overdue books, with `days_overdue` and `late_fee` for each.
The late fee is $0.50 per day.

### `GET /api/stats`

Totals for the library: `total_books`, `checked_out`, `available`, `overdue`,
and `percent_overdue`.
