
import unittest
import sys
import os

sys.path.append(os.path.abspath("src"))

from models import Book, Loan, Member, Reservation
from services import validate_book, validate_member


class TestModels(unittest.TestCase):

    def test_book(self):
        book = Book("B101", "Python Basics")
        self.assertEqual(book.book_id, "B101")
        self.assertEqual(book.title, "Python Basics")

    def test_member(self):
        member = Member("M101")
        self.assertEqual(member.member_id, "M101")

    def test_loan(self):
        loan = Loan("L101", "B101", "M101")
        self.assertEqual((loan.loan_id, loan.book_id, loan.member_id),
                         ("L101", "B101", "M101"))

    def test_reservation(self):
        reservation = Reservation("R101", "B101", "M101")
        self.assertEqual((reservation.reservation_id, reservation.book_id,
                          reservation.member_id), ("R101", "B101", "M101"))

    def test_blank_book_id_is_rejected(self):
        with self.assertRaises(ValueError):
            Book("", "Python Basics")

    def test_whitespace_required_values_are_rejected(self):
        with self.assertRaises(ValueError):
            Book("B101", "   ")
        with self.assertRaises(ValueError):
            Member("   ")
        with self.assertRaises(ValueError):
            Loan("L101", "B101", "")
        with self.assertRaises(ValueError):
            Reservation("R101", "", "M101")

    def test_valid_book(self):
        self.assertTrue(validate_book("B101", "Python Basics"))

    def test_invalid_book(self):
        self.assertFalse(validate_book("", ""))

    def test_valid_member(self):
        self.assertTrue(validate_member("M101"))

    def test_invalid_member(self):
        self.assertFalse(validate_member(""))


if __name__ == "__main__":
    unittest.main()
