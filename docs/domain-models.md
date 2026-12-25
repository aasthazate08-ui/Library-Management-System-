# Domain Models

The classes in `src/models.py` represent the core library records:

- `Book` stores a book ID and title.
- `Member` stores a member ID.
- `Loan` links a loan ID, book ID, and member ID.
- `Reservation` links a reservation ID, book ID, and member ID.

## Assumptions

- IDs and required text values must be strings containing at least one non-whitespace character. Invalid construction raises `ValueError`.
- Values are retained as provided; validation does not trim or normalize them.
- Loan and reservation models store related IDs but do not check that the referenced book or member exists.
- Dates, status, persistence, and uniqueness checks are outside the scope of these basic domain models.
