# SQLite Repository Design

## 1. Overview

The Library Management System uses SQLite as its persistent storage layer. The repository is responsible for creating database tables and storing and retrieving library domain objects.

## 2. Database Tables

### Books
- `book_id`: TEXT, Primary Key
- `title`: TEXT, NOT NULL

### Members
- `member_id`: TEXT, Primary Key

### Loans
- `loan_id`: TEXT, Primary Key
- `book_id`: TEXT, Foreign Key referencing Books
- `member_id`: TEXT, Foreign Key referencing Members

### Reservations
- `reservation_id`: TEXT, Primary Key
- `book_id`: TEXT, Foreign Key referencing Books
- `member_id`: TEXT, Foreign Key referencing Members

## 3. Relationships

- A loan must reference an existing book and member.
- A reservation must reference an existing book and member.
- Foreign key constraints help maintain database integrity.

## 4. Repository Operations

The `LibraryRepository` class provides create and read operations for:
- Books
- Members
- Loans
- Reservations

SQL queries use parameterized placeholders (`?`) to safely pass values to SQLite.

## 5. Design Assumptions

- IDs are stored as TEXT to support both numeric and alphanumeric identifiers.
- Each book, member, loan, and reservation has a unique primary key.
- Loans and reservations reference existing books and members.
- The repository uses SQLite's local database file, `library.db`, by default.
- Missing records return `None`.
- Database connections are closed after repository operations.

## 6. Testing

Repository tests use temporary database files to avoid modifying the application's main database.

The test suite verifies:
- Creating and retrieving books and members.
- Creating and retrieving loans and reservations.
- Handling missing records.
- Model validation.

Test command:

```bash
python -m unittest discover -s tests -v
```

Latest verified result: 18 tests passed.
