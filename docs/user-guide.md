
# Library Management System – User Guide

## 1. Introduction
The Library Management System is a Python application that manages library reservations using an SQLite database.

## 2. Starting the Application
1. Open the project folder in Visual Studio Code.
2. Open the terminal.
3. Run the command:

```bash
python src/main.py
```

4. The Reservation Management Menu will appear.

## 3. Menu Options

### Option 1: View All Reservations
Displays all reservation records stored in the database.

### Option 2: Update Reservation Status
1. Enter menu choice `2`.
2. Enter the Reservation ID.
3. Enter the new status:
   - Pending
   - Approved
   - Cancelled
4. The application displays a success or failure message.

### Option 3: Search Reservation
1. Enter menu choice `3`.
2. Enter the Reservation ID.
3. The matching reservation will be displayed if it exists.

### Option 4: Exit
Enter menu choice `4` to exit the application.

### Option 5: Reservation Status Summary
Displays the number of Pending, Approved, and Cancelled reservations along with the total.

## 4. Reservation Statuses
- **Pending:** Reservation is awaiting a decision.
- **Approved:** Reservation has been approved.
- **Cancelled:** Reservation has been cancelled.

## 5. Running Tests
To run automated tests, enter:

```bash
python -m unittest discover -s tests
```

## 6. Troubleshooting
- Ensure Python is installed.
- Run commands from the project root folder.
- Check that the SQLite database file is available.
- If an error occurs, read the terminal message carefully.
