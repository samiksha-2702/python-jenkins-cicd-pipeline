#!/bin/bash

set -euo pipefail

LOG_FILE="${1:-}"

if [[ -z "$LOG_FILE" ]]; then
    echo "Usage: bash validate_logs.sh <log-file>"
    exit 2
fi

if [[ ! -f "$LOG_FILE" ]]; then
    echo "Error: Log file '$LOG_FILE' not found."
    exit 1
fi

echo "Validating test log: $LOG_FILE"

if grep -Eiq '[0-9]+ (failed|error|errors)' "$LOG_FILE"; then
    echo "Validation failed: Test failures or errors detected."
    exit 1
fi

if ! grep -Eq '[0-9]+ passed' "$LOG_FILE"; then
    echo "Validation failed: Pytest success summary not found."
    exit 1
fi

echo "Log validation passed: No test failures detected."
