#!/bin/bash

set -e

echo "Starting Python project setup..."

if ! command -v python3 >/dev/null 2>&1; then
    echo "Error: Python3 is not installed."
    exit 1
fi

python3 -m venv .venv

source .venv/bin/activate

pip install --upgrade pip
pip install -r requirements.txt

echo "Python environment setup completed successfully!"
