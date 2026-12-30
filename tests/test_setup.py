print("Testing Library Management System setup...")

import os

if os.path.exists("scripts/run.sh"):
    print("Run script found!")

if os.path.exists("scripts/backup.sh"):
    print("Backup script found!")

print("Setup test completed!")