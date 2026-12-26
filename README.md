# Library Management System

## Project Overview
The Library Management System is a Python-based application designed to manage library books, members, and book reservations. It uses an SQLite database to store and manage library information.

## Features
- Book and member management
- Reservation management
- View all reservations
- Search reservations by ID
- Update reservation status
- Reservation status validation
- Handle invalid reservation IDs
- Reservation status summary
- SQLite database integration
- Interactive command-line menu

## Technologies Used
- Python
- SQLite
- Visual Studio Code

## Project Structure
```text
Library-Management-System/
├── data/
├── docs/
├── src/
│   ├── main.py
│   ├── repository.py
│   ├── reservation_service.py
│   ├── reservation_validator.py
│   ├── reservations_controller.py
│   └── reservation_manager.py
├── tests/
├── library.db
├── README.md
└── .gitignore
```

## Reservation Statuses
- Pending
- Approved
- Cancelled

## How to Run
1. Install Python.
2. Open the project folder in Visual Studio Code.
3. Open the terminal.
4. Run:

```bash
python src/main.py
```

5. Select an option from the Reservation Management Menu.

## Sample Menu
```text
===== Reservation Management Menu =====
1. View All Reservations
2. Update Reservation Status
3. Search Reservation
4. Exit
5. Reservation Status Summary
```

## Database
The project uses SQLite to store library information and reservations.

## Testing
Automated tests are available in the tests folder.

Run the test suite using:

```bash
python -m unittest discover -s tests
```

All 9 tests passed during project verification.

## Future Improvements
- Add a graphical user interface
- Improve reservation search options
- Add book availability tracking
- Improve error handling

## Author
Library Management System Project

