
import unittest
import sys
import os

sys.path.append(os.path.abspath("src"))

from models import Book, Member
from services import validate_book, validate_member


class TestModels(unittest.TestCase):

    def test_book(self):
        book = Book("B101", "Python Basics")
        self.assertEqual(book.book_id, "B101")
        self.assertEqual(book.title, "Python Basics")

    def test_member(self):
        member = Member("M101")
        self.assertEqual(member.member_id, "M101")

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
