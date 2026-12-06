"""JSON API routes. See docs/API.md."""

from flask import Blueprint, current_app, jsonify, request

from .pagination import paginate

api = Blueprint("api", __name__)


def library():
    return current_app.library


def error(message, status):
    return jsonify({"error": message}), status


@api.get("/books")
def list_books():
    available = request.args.get("available")
    if available is not None:
        available = bool(available)
    books = library().list_books(
        q=request.args.get("q"),
        sort=request.args.get("sort"),
        available=available,
    )
    page = max(request.args.get("page", 1, type=int), 1)
    per_page = min(max(request.args.get("per_page", 5, type=int), 1), 50)
    result = paginate(books, page, per_page)
    result["books"] = result.pop("items")
    return jsonify(result)


@api.get("/books/<int:book_id>")
def get_book(book_id):
    book = library().get_book(book_id)
    if book is None:
        return jsonify({"error": "Book not found"})
    return jsonify(book)


@api.post("/books")
def create_book():
    data = request.get_json()
    book = library().add_book(data["title"], data["author"], int(data["year"]), data["genre"])
    return jsonify(book), 201


@api.post("/books/<int:book_id>/checkout")
def checkout(book_id):
    data = request.get_json(silent=True) or {}
    try:
        book = library().checkout(book_id, data.get("member_id"))
    except LookupError as problem:
        return error(str(problem), 404)
    except ValueError as problem:
        return error(str(problem), 409)
    return jsonify(book)


@api.post("/books/<int:book_id>/return")
def return_book(book_id):
    try:
        result = library().return_book(book_id)
    except LookupError as problem:
        return error(str(problem), 404)
    except ValueError as problem:
        return error(str(problem), 409)
    return jsonify(result)


@api.get("/members/<int:member_id>")
def get_member(member_id):
    member = library().get_member(member_id)
    if member is None:
        return error("Member not found", 404)
    return jsonify(member)


@api.post("/members")
def create_member():
    data = request.get_json(silent=True) or {}
    if not data.get("name") or not data.get("email"):
        return error("name and email are required", 400)
    return jsonify(library().add_member(data["name"], data["email"])), 201


@api.get("/overdue")
def overdue():
    return jsonify({"overdue": library().overdue_report()})


@api.get("/stats")
def stats():
    return jsonify(library().stats())
