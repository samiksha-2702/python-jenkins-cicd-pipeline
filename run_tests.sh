#!/bin/bash

set -e

echo "Starting automated tests..."

if [ ! -d ".venv" ]; then
    echo "Virtual environment not found. Run setup.sh first."
    exit 1
fi

.venv/bin/python -m pytest -v

echo "All tests completed successfully!"
