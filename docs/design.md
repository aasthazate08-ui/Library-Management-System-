
# Library Management System – Design Document

## 1. System Architecture

The Library Management System follows a modular architecture. Different modules handle user interaction, reservation management, validation, and database operations.

## 2. Architecture Flow

```text
User
 |
 v
main.py
 |
 v
reservations_controller.py
 |
 v
reservation_manager.py
 |
 v
reservation_service.py
 |
 v
repository.py
 |
 v
SQLite Database (library.db)
```

## 3. Module Description

### main.py
- Displays the command-line menu.
- Accepts user choices.
- Calls the relevant application functions.

### reservations_controller.py
- Handles reservation-related requests.
- Connects the menu with reservation management logic.

### reservation_manager.py
- Manages reservation operations.
- Handles reservation status updates.

### reservation_service.py
- Provides reservation-related service operations.

### reservation_validator.py
- Validates reservation status values.
- Rejects unsupported statuses.

### repository.py
- Handles SQLite database operations.
- Retrieves reservations.
- Updates reservation records.

## 4. Database Design

The reservation table contains:

| Field | Description |
|---|---|
| reservation_id | Unique reservation identifier |
| book_id | Book identifier |
| member_id | Member identifier |
| reservation_date | Date of reservation |
| status | Reservation status |

## 5. Data Flow

1. The user selects an option from the menu.
2. The main program forwards the request to the relevant module.
3. The manager and service layers handle the request.
4. The validator checks status inputs when needed.
5. The repository accesses the SQLite database.
6. The result is returned and displayed to the user.

## 6. Future Improvements
- Graphical user interface
- Book availability tracking
- Enhanced search capabilities
- Improved error handling
