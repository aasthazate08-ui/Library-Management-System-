#!/bin/bash

echo "Starting Library Management System..."

if [ -f main.py ]; then
    python main.py
else
    echo "main.py is not created yet."
    echo "Waiting for teammates to complete the application."
fi