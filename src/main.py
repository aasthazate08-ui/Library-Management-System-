from models import Book, Member
from services import validate_book, validate_member


def main():
    print("Library Book Lending System")
    print("1. Add Book")
    print("2. View Books")
    print("3. Add Member")
    print("4. Issue Book")
    print("5. Return Book")
    print("6. Exit")

    choice = input("Enter your choice: ")

    if choice == "1":
        book_id = input("Enter Book ID: ")
        title = input("Enter Book Title: ")

        if validate_book(book_id, title):
            book = Book(book_id, title)
            print("Book added successfully!")
        else:
            print("Invalid Book Details!")

    elif choice == "3":
        member_id = input("Enter Member ID: ")

        if validate_member(member_id):
            member = Member(member_id)
            print("Member added successfully!")
        else:
            print("Invalid Member ID!")

    elif choice == "6":
        print("Thank you!")

    else:
        print("This option is not implemented yet.")


if __name__ == "__main__":
    main()