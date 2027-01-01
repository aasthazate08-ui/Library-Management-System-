#!/bin/bash

echo "Creating backup..."

mkdir -p backup

if compgen -G "*.py" > /dev/null; then
    cp *.py backup/
    echo "Backup completed successfully!"
else
    echo "No Python files found yet."
    echo "Backup folder is ready."
fi