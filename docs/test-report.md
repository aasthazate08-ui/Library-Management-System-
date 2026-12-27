# Library Management System – Test Report

## 1. Project Information
- **Project Name:** Library Management System
- **Language:** Python
- **Database:** SQLite
- **Testing Environment:** Visual Studio Code, PowerShell

## 2. Automated Testing

Test command:

```bash
python -m unittest discover -s tests
```

**Result:**
- Total tests passed: 9
- Failures: 0
- Errors: 0
- Overall status: PASS

## 3. Manual Testing

| Test Case | Description | Result |
|---|---|---|
| TC01 | View all reservations | PASS |
| TC02 | Update reservation status | PASS |
| TC03 | Search reservation by ID | PASS |
| TC04 | Exit application | PASS |
| TC05 | Display reservation status summary | PASS |

## 4. Validation Testing
- Valid statuses: Pending, Approved, Cancelled
- Invalid status input is rejected.
- Invalid reservation IDs are handled.

## 5. Conclusion
The Library Management System was tested successfully. All 9 automated tests passed, and the main reservation menu features were verified through manual testing.
