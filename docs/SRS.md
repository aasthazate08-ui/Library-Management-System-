
# Software Requirements Specification (SRS)
## Library Management System

## 1. Introduction

### 1.1 Purpose
The purpose of this project is to develop a Python-based Library Management System that stores and manages library information and book reservations.

### 1.2 Scope
The system provides a command-line interface and uses an SQLite database to manage reservation records.

### 1.3 Technologies
- Python
- SQLite
- Visual Studio Code

## 2. Functional Requirements

- FR01: The system shall display all reservation records.
- FR02: The system shall allow users to search reservations by ID.
- FR03: The system shall allow users to update reservation status.
- FR04: The system shall validate reservation status inputs.
- FR05: The system shall display a reservation status summary.
- FR06: The system shall handle invalid reservation IDs.
- FR07: The system shall allow users to exit the application.

## 3. Non-Functional Requirements

- NFR01: The application shall provide a simple command-line interface.
- NFR02: Reservation data shall be stored in SQLite.
- NFR03: The application shall handle invalid inputs gracefully.
- NFR04: The code shall be organized into separate modules.

## 4. Reservation Statuses

The system supports:
- Pending
- Approved
- Cancelled

## 5. Database Requirements

The database shall store reservation details, including:
- Reservation ID
- Book ID
- Member ID
- Reservation Date
- Reservation Status

## 6. Future Enhancements

- Graphical user interface
- Book availability tracking
- Advanced search functionality
- Improved error handling
