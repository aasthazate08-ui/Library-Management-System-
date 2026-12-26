
import sqlite3


class LibraryRepository:
    def __init__(self, db_path="library.db"):
        self.db_path = db_path
        self.create_tables()

    def connect(self):
        connection = sqlite3.connect(self.db_path)
        connection.execute("PRAGMA foreign_keys = ON")
        return connection

    def create_tables(self):
        with self.connect() as conn:
            conn.executescript("""
                CREATE TABLE IF NOT EXISTS Book (
                    book_id INTEGER PRIMARY KEY AUTOINCREMENT,
                    title TEXT NOT NULL,
                    author TEXT NOT NULL,
                    isbn TEXT UNIQUE
                );

                CREATE TABLE IF NOT EXISTS Member (
                    member_id INTEGER PRIMARY KEY AUTOINCREMENT,
                    name TEXT NOT NULL,
                    email TEXT UNIQUE NOT NULL
                );

                CREATE TABLE IF NOT EXISTS Loan (
                    loan_id INTEGER PRIMARY KEY AUTOINCREMENT,
                    book_id INTEGER NOT NULL,
                    member_id INTEGER NOT NULL,
                    loan_date TEXT NOT NULL,
                    return_date TEXT,
                    FOREIGN KEY (book_id) REFERENCES Book(book_id),
                    FOREIGN KEY (member_id) REFERENCES Member(member_id)
                );

                CREATE TABLE IF NOT EXISTS Reservation (
                    reservation_id INTEGER PRIMARY KEY AUTOINCREMENT,
                    book_id INTEGER NOT NULL,
                    member_id INTEGER NOT NULL,
                    reservation_date TEXT NOT NULL,
                    status TEXT NOT NULL DEFAULT 'Pending',
                    FOREIGN KEY (book_id) REFERENCES Book(book_id),
                    FOREIGN KEY (member_id) REFERENCES Member(member_id)
                );
            """)

    def create_book(self, title, author, isbn=None):
        with self.connect() as conn:
            cursor = conn.execute(
                "INSERT INTO Book (title, author, isbn) VALUES (?, ?, ?)",
                (title, author, isbn)
            )
            return cursor.lastrowid

    def get_book(self, book_id):
        with self.connect() as conn:
            return conn.execute(
                "SELECT * FROM Book WHERE book_id = ?",
                (book_id,)
            ).fetchone()




    
    def create_member(self, name, email):
        with self.connect() as conn:
            cursor = conn.execute(
                "INSERT INTO Member (name, email) VALUES (?, ?)",
                (name, email)
            )
            return cursor.lastrowid

    def get_member(self, member_id):
        with self.connect() as conn:
            return conn.execute(
                "SELECT * FROM Member WHERE member_id = ?",
                (member_id,)
            ).fetchone()
        
    def update_book(self, book_id, title, author, isbn=None):
        with self.connect() as conn:
            cursor = conn.execute(
                "UPDATE Book SET title = ?, author = ?, isbn = ? WHERE book_id = ?",
                (title, author, isbn, book_id)
            )
            return cursor.rowcount > 0

    def delete_book(self, book_id):
        with self.connect() as conn:
            cursor = conn.execute(
                "DELETE FROM Book WHERE book_id = ?",
                (book_id,)
            )
            return cursor.rowcount > 0
            
    def update_member(self, member_id, name, email):
        with self.connect() as conn:
            cursor = conn.execute(
                "UPDATE Member SET name = ?, email = ? WHERE member_id = ?",
                (name, email, member_id)
            )
            return cursor.rowcount > 0

    def delete_member(self, member_id):
        with self.connect() as conn:
            cursor = conn.execute(
                "DELETE FROM Member WHERE member_id = ?",
                (member_id,)
            )
            return cursor.rowcount > 0    
        
    def create_loan(self, book_id, member_id, loan_date):
        with self.connect() as conn:
            cursor = conn.execute(
                """
                INSERT INTO Loan (book_id, member_id, loan_date)
                VALUES (?, ?, ?)
                """,
                (book_id, member_id, loan_date)
            )
            return cursor.lastrowid

    def get_loan(self, loan_id):
        with self.connect() as conn:
            return conn.execute(
                "SELECT * FROM Loan WHERE loan_id = ?",
                (loan_id,)
            ).fetchone()

    def return_book(self, loan_id, return_date):
        with self.connect() as conn:
            cursor = conn.execute(
                """
                UPDATE Loan
                SET return_date = ?
                WHERE loan_id = ?
                AND return_date IS NULL
                """,
                (return_date, loan_id)
            )
            return cursor.rowcount > 0

    def create_reservation(
        self, book_id, member_id, reservation_date
    ):
        with self.connect() as conn:
            cursor = conn.execute(
                """
                INSERT INTO Reservation (
                    book_id, member_id, reservation_date
                )
                VALUES (?, ?, ?)
                """,
                (book_id, member_id, reservation_date)
            )
            return cursor.lastrowid

    def get_reservation(self, reservation_id):
        with self.connect() as conn:
            return conn.execute(
                "SELECT * FROM Reservation WHERE reservation_id = ?",
                (reservation_id,)
            ).fetchone()

    def update_reservation(self, reservation_id, name, date, time, guests):
        with self.connect() as conn:
           conn.execute(
               """
               UPDATE Reservation
               SET name = ?, date = ?, time = ?, guests = ?
               WHERE reservation_id = ?
               """,
               (name, date, time, guests, reservation_id)
           )
           conn.commit()

    def delete_reservation(self, reservation_id):
        with self.connect() as conn:
            conn.execute(
               "DELETE FROM Reservation WHERE reservation_id = ?",
               (reservation_id,)
            )
            conn.commit()

    def get_all_reservations(self):
        with self.connect() as conn:
            return conn.execute(
                "SELECT * FROM Reservation"
            ).fetchall()

    def search_reservations(self, customer_name):
        with self.connect() as conn:
            return conn.execute(
                """
                SELECT * FROM Reservation
                WHERE customer_name LIKE ?
                """,
                (f"%{customer_name}%",)
            ).fetchall()

    def count_reservations(self):
        with self.connect() as conn:
            return conn.execute(
                "SELECT COUNT(*) FROM Reservation"
            ).fetchone()[0]

    def reservation_exists(self, reservation_id):
        with self.connect() as conn:
            return conn.execute(
                """
                SELECT EXISTS(
                    SELECT 1 FROM Reservation
                    WHERE reservation_id = ?
                )
                """,
                (reservation_id,)
            ).fetchone()[0]
        
    def get_reservations_by_date(self, date):
        with self.connect() as conn:
            return conn.execute(
                """
                SELECT * FROM Reservation
                WHERE date = ?
                ORDER BY time
                """,
                (date,)
            ).fetchall()

    def get_upcoming_reservations(self):
        with self.connect() as conn:
            return conn.execute(
                """
                SELECT * FROM Reservation
                WHERE date >= date('now')
                ORDER BY date, time
                """
            ).fetchall()

    def get_reservation_by_phone(self, phone):
        with self.connect() as conn:
            return conn.execute(
                """
                SELECT * FROM Reservation
                WHERE phone = ?
                """,
                (phone,)
            ).fetchall()


    def get_reservation_by_customer(self, customer_name):
        with self.connect() as conn:
            return conn.execute(
                """
                SELECT * FROM Reservation
                WHERE customer_name = ?
                """,
                (customer_name,)
            ).fetchall()


    def get_reservations_by_guest_count(self, guests):
        with self.connect() as conn:
            return conn.execute(
                """
                SELECT * FROM Reservation
                WHERE guests = ?
                ORDER BY date, time
                """,
                (guests,)
            ).fetchall()


    def get_reservations_by_date_range(self, start_date, end_date):
        with self.connect() as conn:
            return conn.execute(
                """
                SELECT * FROM Reservation
                WHERE date BETWEEN ? AND ?
                ORDER BY date, time
                """,
                (start_date, end_date)
            ).fetchall()


    def get_latest_reservations(self, limit=10):
        with self.connect() as conn:
            return conn.execute(
                """
                SELECT * FROM Reservation
                ORDER BY reservation_id DESC
                LIMIT ?
                """,
                (limit,)
            ).fetchall()


    def clear_all_reservations(self):
        with self.connect() as conn:
            conn.execute("DELETE FROM Reservation")
            conn.commit()


    def get_total_guests(self):
        with self.connect() as conn:
            return conn.execute(
                "SELECT SUM(guests) FROM Reservation"
            ).fetchone()[0] or 0


    def get_today_reservations(self):
        with self.connect() as conn:
            return conn.execute(
                """
                SELECT * FROM Reservation
                WHERE date = date('now')
                ORDER BY time
                """
            ).fetchall()


    def get_reservation_count_by_date(self, date):
        with self.connect() as conn:
            return conn.execute(
                """
                SELECT COUNT(*) FROM Reservation
                WHERE date = ?
                """,
                (date,)
            ).fetchone()[0]
    def update_reservation_status(self, reservation_id, status):
        with self.connect() as conn:
            cursor = conn.execute(
              """
              UPDATE Reservation
              SET status = ?
              WHERE reservation_id = ?
              """,
              (status, reservation_id)
            )
            return cursor.rowcount > 0

        
