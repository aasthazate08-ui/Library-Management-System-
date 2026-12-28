
import tempfile
import unittest
import os

from src.models import Book, Member, Loan, Reservation
from src.repository import LibraryRepository


class TestLibraryRepository(unittest.TestCase):

    def setUp(self):
        self.temp_db = tempfile.NamedTemporaryFile(delete=False)
        self.temp_db.close()
        self.repository = LibraryRepository(self.temp_db.name)

    def tearDown(self):
        self.repository = None
        os.remove(self.temp_db.name)

    def test_create_and_get_book(self):
        book = Book("B1", "Python Basics")
        self.repository.create_book(book)

        result = self.repository.get_book("B1")

        self.assertEqual(result.book_id, "B1")
        self.assertEqual(result.title, "Python Basics")

    def test_create_and_get_member(self):
        member = Member("M1")
        self.repository.create_member(member)

        result = self.repository.get_member("M1")

        self.assertEqual(result.member_id, "M1")

    def test_create_and_get_loan(self):
        self.repository.create_book(Book("B1", "Python Basics"))
        self.repository.create_member(Member("M1"))

        loan = Loan("L1", "B1", "M1")
        self.repository.create_loan(loan)

        result = self.repository.get_loan("L1")

        self.assertEqual(result.loan_id, "L1")
        self.assertEqual(result.book_id, "B1")
        self.assertEqual(result.member_id, "M1")

    def test_create_and_get_reservation(self):
        self.repository.create_book(Book("B1", "Python Basics"))
        self.repository.create_member(Member("M1"))

        reservation = Reservation("R1", "B1", "M1")
        self.repository.create_reservation(reservation)

        result = self.repository.get_reservation("R1")

        self.assertEqual(result.reservation_id, "R1")
        self.assertEqual(result.book_id, "B1")
        self.assertEqual(result.member_id, "M1")

    def test_missing_book_returns_none(self):
        self.assertIsNone(self.repository.get_book("UNKNOWN"))

    def test_missing_member_returns_none(self):
        self.assertIsNone(self.repository.get_member("UNKNOWN"))

    def test_missing_loan_returns_none(self):
        self.assertIsNone(self.repository.get_loan("UNKNOWN"))

    def test_missing_reservation_returns_none(self):
        self.assertIsNone(self.repository.get_reservation("UNKNOWN"))

    def test_list_books(self):
        self.repository.create_book(Book("B1", "Python Basics"))
        self.repository.create_book(Book("B2", "Java Basics"))

        result = self.repository.list_books()

        self.assertEqual(len(result), 2)

    def test_search_books(self):
        self.repository.create_book(Book("B1", "Python Basics"))
        self.repository.create_book(Book("B2", "Java Basics"))

        result = self.repository.search_books("Python")

        self.assertEqual(len(result), 1)
        self.assertEqual(result[0].book_id, "B1")

if __name__ == "__main__":
    unittest.main()




