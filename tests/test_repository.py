
import unittest
import tempfile
import shutil
import os

from src.repository import LibraryRepository


class TestLibraryRepository(unittest.TestCase):

    def setUp(self):
        self.temp_dir = tempfile.mkdtemp()
        self.db_path = os.path.join(self.temp_dir, "test.db")
        self.repo = LibraryRepository(self.db_path)

    def tearDown(self):
        self.repo = None
        shutil.rmtree(self.temp_dir, ignore_errors=True)

    def test_create_and_read_book(self):
        book_id = self.repo.create_book(
            "Python Basics", "John Smith"
        )

        book = self.repo.get_book(book_id)

        self.assertEqual(book[1], "Python Basics")
        self.assertEqual(book[2], "John Smith")

    def test_create_and_read_member(self):
        member_id = self.repo.create_member(
            "Alice", "alice@example.com"
        )

        member = self.repo.get_member(member_id)

        self.assertEqual(member[1], "Alice")
        self.assertEqual(member[2], "alice@example.com")

    def test_update_book(self):
        book_id = self.repo.create_book(
            "Python Basics", "John", "111"
        )

        result = self.repo.update_book(
            book_id, "Advanced Python", "John", "111"
        )

        self.assertTrue(result)

        book = self.repo.get_book(book_id)
        self.assertEqual(book[1], "Advanced Python")

    def test_delete_book(self):
        book_id = self.repo.create_book(
            "Python Basics", "John", "111"
        )

        result = self.repo.delete_book(book_id)

        self.assertTrue(result)
        self.assertIsNone(self.repo.get_book(book_id))

    def test_update_member(self):
        member_id = self.repo.create_member(
            "Alice", "alice@example.com"
        )

        result = self.repo.update_member(
            member_id, "Bob", "bob@example.com"
        )

        self.assertTrue(result)

        member = self.repo.get_member(member_id)
        self.assertEqual(member[1], "Bob")
        self.assertEqual(member[2], "bob@example.com")

    def test_delete_member(self):
        member_id = self.repo.create_member(
            "Alice", "alice@example.com"
        )

        result = self.repo.delete_member(member_id)

        self.assertTrue(result)
        self.assertIsNone(self.repo.get_member(member_id))

    def test_create_loan(self):
        book_id = self.repo.create_book(
            "Python Basics", "John", "111"
        )

        member_id = self.repo.create_member(
            "Alice", "alice@example.com"
        )

        loan_id = self.repo.create_loan(
            book_id, member_id, "2026-12-26"
        )

        self.assertIsNotNone(loan_id)

    def test_create_and_read_loan(self):
        book_id = self.repo.create_book(
            "Python Basics", "John", "222"
        )

        member_id = self.repo.create_member(
            "Bob", "bob@example.com"
        )

        loan_id = self.repo.create_loan(
            book_id, member_id, "2026-12-26"
        )

        loan = self.repo.get_loan(loan_id)

        self.assertIsNotNone(loan)
        self.assertEqual(loan[1], book_id)
        self.assertEqual(loan[2], member_id)

    def test_return_book(self):
        book_id = self.repo.create_book(
            "Python Basics", "John", "333"
        )

        member_id = self.repo.create_member(
            "Alice", "alice@example.com"
        )

        loan_id = self.repo.create_loan(
            book_id, member_id, "2026-12-26"
        )

        result = self.repo.return_book(
            loan_id, "2026-12-27"
        )

        self.assertTrue(result)

        loan = self.repo.get_loan(loan_id)
        self.assertEqual(loan[4], "2026-12-27")

if __name__ == "__main__":
    unittest.main()
