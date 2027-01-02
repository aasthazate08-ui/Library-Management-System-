# Library Management System

## Project Description
This project manages library books and records.

## Requirements
- Python 3
- VS Code
- Linux Terminal

## How to Run
Run the following command:

bash scripts/run.sh

## Backup
Run the backup script:

bash scripts/backup.sh
## Backup Instructions

To create a backup, run:

bash scripts/backup.sh

The backup folder will be created automatically.

All available Python files will be copied
into the backup folder.

## Testing

Run the test file using:

python tests/test_setup.py
## Phase 3 - Student 5 (ops/run-and-logs) Notes
- Run CLI on Linux/WSL using python3 -m src.main (note: scripts/run.sh currently checks for main.py in the repo root; coordinate with Student 1/4 if updating src/main.py path).
- Capture console/log output to a file when testing: python3 -m src.main 2>&1 | tee logs/phase3-run.log (ignore logs/ in .gitignore if needed).
- Troubleshooting:
  - Permission denied on scripts: run chmod +x scripts/run.sh scripts/backup.sh.
  - sqlite3.OperationalError: database is locked: close open CLI/DB handles before running scripts/backup.sh.
  - Dependency status: issue_book and return_and_overdue are not yet in src/services.py on main, so full end-to-end workflow execution is pending teammates' Phase 3 PRs.
