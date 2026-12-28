
from src.models import Book, Loan, Member, Reservation
from src.services import validate_book, validate_member
from src.repository import LibraryRepository

def main():
    repository = LibraryRepository()

    print("Library Book Lending System")
    print("1. Add Book")
    print("2. View Books")
    print("3. Add Member")
    print("4. Issue Book")
    print("5. Reserve Book")
    print("6. Return Book")
    print("7. Exit")
    print("8. Search Books")

    choice = input("Enter your choice: ")

    if choice == "1":
        book_id = input("Enter Book ID: ")
        title = input("Enter Book Title: ")

        if validate_book(book_id, title):
            book = Book(book_id, title)
            repository.create_book(book)
            print("Book added successfully!")
        else:
            print("Invalid Book Details!")

    elif choice == "2":
        books = repository.list_books()

        if books:
            for book in books:
                print(f"{book.book_id} - {book.title}")
        else:
            print("No books found.")

    elif choice == "8":
        keyword = input("Enter Book ID or Title to search: ")
        books = repository.search_books(keyword)

        if books:
            for book in books:
                print(f"{book.book_id} - {book.title}")
        else:
            print("No matching books found.")

    elif choice == "3":
        member_id = input("Enter Member ID: ")

        if validate_member(member_id):
            member = Member(member_id)
            print("Member added successfully!")
        else:
            print("Invalid Member ID!")

    elif choice == "4":
        loan_id = input("Enter Loan ID: ")
        book_id = input("Enter Book ID: ")
        member_id = input("Enter Member ID: ")

        try:
            loan = Loan(loan_id, book_id, member_id)
            print("Loan created successfully!")
        except ValueError as error:
            print(f"Invalid loan details: {error}")

    elif choice == "5":
        reservation_id = input("Enter Reservation ID: ")
        book_id = input("Enter Book ID: ")
        member_id = input("Enter Member ID: ")

        try:
            reservation = Reservation(reservation_id, book_id, member_id)
            print("Reservation created successfully!")
        except ValueError as error:
            print(f"Invalid reservation details: {error}")

    elif choice == "7":
        print("Thank you!")

    else:
        print("This option is not implemented yet.")


if __name__ == "__main__":
    main()
