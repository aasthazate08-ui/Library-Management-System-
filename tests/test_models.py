import unittest
import sys
import os

sys.path.append(os.path.abspath("src"))

from models import Book, Member


class TestModels(unittest.TestCase):

    def test_book(self):
        book = Book("B101", "Python Basics")
        self.assertEqual(book.book_id, "B101")
        self.assertEqual(book.title, "Python Basics")

    def test_member(self):
        member = Member("M101")
        self.assertEqual(member.member_id, "M101")


if __name__ == "__main__":
    unittest.main()