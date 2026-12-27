from repository import LibraryRepository
from reservation_validator import ReservationValidator
from reservation_manager import ReservationManager

def main():
    repository = LibraryRepository()
    validator = ReservationValidator()
    manager = ReservationManager(repository)

    while True:
        print("\n===== Reservation Management Menu =====")
        print("1. View All Reservations")
        print("2. Update Reservation Status")
        print("3. Search Reservation")
        print("4. Exit")
        print("5. Reservation Status Summary")

        choice = input("Enter your choice: ")

        if choice == "1":
            reservations = repository.get_all_reservations()

            print("\n===== All Reservations =====")

            for reservation in reservations:
                print(reservation)

            if not reservations:
                print("No reservations found.")

        elif choice == "2":
            try:
                reservation_id = int(input("Enter Reservation ID: "))
                status = input("Enter new status (Pending/Approved/Cancelled): ")

                result = manager.update_reservation_status(
                reservation_id, status
                )

                print(result)

            except ValueError:
                print("Please enter a valid numeric Reservation ID.")

        elif choice == "3":
            try:
                reservation_id = int(input("Enter Reservation ID to search: "))

                reservation = repository.get_reservation(reservation_id)

                if reservation:
                    print("\n===== Reservation Found =====")
                    print(reservation)
                else:
                    print("Reservation not found.")

            except ValueError:
                print("Please enter a valid numeric Reservation ID.")

        elif choice == "4":
            print("Exiting program...")
            break


        elif choice == "5":
            reservations = repository.get_all_reservations()

            pending = sum(1 for r in reservations if r[4] == "Pending")
            approved = sum(1 for r in reservations if r[4] == "Approved")
            cancelled = sum(1 for r in reservations if r[4] == "Cancelled")

            print("\n===== Reservation Status Summary =====")
            print("Pending:", pending)
            print("Approved:", approved)
            print("Cancelled:", cancelled)
            print("Total Reservations:", len(reservations))

        else:
            print("Invalid choice. Please try again.")
    
if __name__ == "__main__":
    main()