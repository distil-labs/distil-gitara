#!/bin/bash

# Ruff formatter script that both fixes/sorts imports and formats code
# For use with Zed editor stdin formatting

# Read all stdin content
content=$(cat)

# Write to temp file
temp_file=$(mktemp --suffix=.py)
echo "$content" > "$temp_file"

# Fix imports and other linting issues (suppress output)
uvx ruff check --fix "$temp_file" >/dev/null 2>&1

# Format the code and output to stdout
uvx ruff format "$temp_file" --stdout

# Clean up
rm "$temp_file"