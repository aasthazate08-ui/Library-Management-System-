
"""SQLite repository for library domain objects."""

import sqlite3
from contextlib import contextmanager

from src.models import Book, Member, Loan, Reservation


@contextmanager
def connect_database(database="library.db"):
    connection = sqlite3.connect(database)
    connection.execute("PRAGMA foreign_keys = ON")
    try:
        yield connection
        connection.commit()
    except Exception:
        connection.rollback()
        raise
    finally:
        connection.close()


class LibraryRepository:
    """Store and retrieve library records using SQLite."""

    def __init__(self, database="library.db"):
        self.database = database
        self.create_tables()

    def connect(self):
        return sqlite3.connect(self.database)

    def create_tables(self):
        with connect_database(self.database) as connection:
            connection.executescript("""
                CREATE TABLE IF NOT EXISTS books (
                    book_id TEXT PRIMARY KEY,
                    title TEXT NOT NULL
                );

                CREATE TABLE IF NOT EXISTS members (
                    member_id TEXT PRIMARY KEY
                );

                CREATE TABLE IF NOT EXISTS loans (
                    loan_id TEXT PRIMARY KEY,
                    book_id TEXT NOT NULL,
                    member_id TEXT NOT NULL,
                    FOREIGN KEY (book_id) REFERENCES books(book_id),
                    FOREIGN KEY (member_id) REFERENCES members(member_id)
                );

                CREATE TABLE IF NOT EXISTS reservations (
                    reservation_id TEXT PRIMARY KEY,
                    book_id TEXT NOT NULL,
                    member_id TEXT NOT NULL,
                    FOREIGN KEY (book_id) REFERENCES books(book_id),
                    FOREIGN KEY (member_id) REFERENCES members(member_id)
                );
            """)

    def create_book(self, book):
        with connect_database(self.database) as connection:
            connection.execute(
                "INSERT INTO books (book_id, title) VALUES (?, ?)",
                (book.book_id, book.title)
            )

    def get_book(self, book_id):
        with connect_database(self.database) as connection:
            row = connection.execute(
                "SELECT book_id, title FROM books WHERE book_id = ?",
                (book_id,)
            ).fetchone()
        return Book(*row) if row else None

    def create_member(self, member):
        with connect_database(self.database) as connection:
            connection.execute(
                "INSERT INTO members (member_id) VALUES (?)",
                (member.member_id,)
            )

    def get_member(self, member_id):
        with connect_database(self.database) as connection:
            row = connection.execute(
                "SELECT member_id FROM members WHERE member_id = ?",
                (member_id,)
            ).fetchone()
        return Member(*row) if row else None

    def create_loan(self, loan):
        with connect_database(self.database) as connection:
            connection.execute(
                """INSERT INTO loans (loan_id, book_id, member_id)
                   VALUES (?, ?, ?)""",
                (loan.loan_id, loan.book_id, loan.member_id)
            )

    def get_loan(self, loan_id):
        with connect_database(self.database) as connection:
            row = connection.execute(
                """SELECT loan_id, book_id, member_id
                   FROM loans WHERE loan_id = ?""",
                (loan_id,)
            ).fetchone()
        return Loan(*row) if row else None

    def create_reservation(self, reservation):
        with connect_database(self.database) as connection:
            connection.execute(
                """INSERT INTO reservations
                   (reservation_id, book_id, member_id)
                   VALUES (?, ?, ?)""",
                (
                    reservation.reservation_id,
                    reservation.book_id,
                    reservation.member_id
                )
            )

    def get_reservation(self, reservation_id):
        with connect_database(self.database) as connection:
            row = connection.execute(
                """SELECT reservation_id, book_id, member_id
                   FROM reservations WHERE reservation_id = ?""",
                (reservation_id,)
            ).fetchone()
        return Reservation(*row) if row else None

    def list_books(self):
        with connect_database(self.database) as connection:
            rows = connection.execute(
                "SELECT book_id, title FROM books"
            ).fetchall()
        return [Book(*row) for row in rows]

    def search_books(self, keyword):
        with connect_database(self.database) as connection:
            rows = connection.execute(
                """
                SELECT book_id, title FROM books
                WHERE book_id LIKE ? OR title LIKE ?
                """,
                (f"%{keyword}%", f"%{keyword}%")
            ).fetchall()
        return [Book(*row) for row in rows]