"""Domain objects for books, members, loans, and reservations."""


def _require_value(field_name, value):
    """Reject missing or whitespace-only required string values."""
    if not isinstance(value, str) or not value.strip():
        raise ValueError(f"{field_name} is required")


class Book:
    """A library book identified by an ID and its title."""

    def __init__(self, book_id, title):
        _require_value("book_id", book_id)
        _require_value("title", title)
        self.book_id = book_id
        self.title = title


class Member:
    """A library member identified by a member ID."""

    def __init__(self, member_id):
        _require_value("member_id", member_id)
        self.member_id = member_id


class Loan:
    """A record linking one borrowed book to one member."""

    def __init__(self, loan_id, book_id, member_id):
        _require_value("loan_id", loan_id)
        _require_value("book_id", book_id)
        _require_value("member_id", member_id)
        self.loan_id = loan_id
        self.book_id = book_id
        self.member_id = member_id


class Reservation:
    """A record linking one reserved book to one member."""

    def __init__(self, reservation_id, book_id, member_id):
        _require_value("reservation_id", reservation_id)
        _require_value("book_id", book_id)
        _require_value("member_id", member_id)
        self.reservation_id = reservation_id
        self.book_id = book_id
        self.member_id = member_id
