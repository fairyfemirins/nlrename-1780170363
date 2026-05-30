#!/usr/bin/env python3
"""
Natural Language File Renamer (nlrename)

A CLI tool to rename files using natural language commands (e.g., "today's date + original name").
Supports:
- Date transformations (today, yesterday, tomorrow, custom formats).
- Case transformations (uppercase, lowercase, title case).
- Regex pattern matching and replacement.
- Dry-run mode for safety.

Usage:
  nlrename "<natural-language-command>" [files...]

Examples:
  nlrename "today's date + original name" *.txt
  nlrename "lowercase" *.JPG
  nlrename "replace 'old' with 'new'" file.txt
"""

import os
import re
import argparse
from datetime import datetime, timedelta
from dateutil.relativedelta import relativedelta


def parse_natural_language(command: str, filename: str) -> str:
    """Parse natural language command and apply transformations to the filename."""
    original_name, ext = os.path.splitext(filename)
    today = datetime.now()
    
    # Date transformations
    if "today" in command:
        date_str = today.strftime("%Y-%m-%d")
        command = command.replace("today's date", date_str)
    if "yesterday" in command:
        yesterday = today - timedelta(days=1)
        date_str = yesterday.strftime("%Y-%m-%d")
        command = command.replace("yesterday's date", date_str)
    if "tomorrow" in command:
        tomorrow = today + timedelta(days=1)
        date_str = tomorrow.strftime("%Y-%m-%d")
        command = command.replace("tomorrow's date", date_str)
    
    # Case transformations
    if "lowercase" in command:
        original_name = original_name.lower()
    if "uppercase" in command:
        original_name = original_name.upper()
    if "title case" in command:
        original_name = original_name.title()
    
    # Regex replacement
    if "replace" in command:
        match = re.search(r'replace ["\'](.*?)["\'] with ["\'](.*?)["\"]', command)
        if match:
            old, new = match.groups()
            original_name = re.sub(re.escape(old), new, original_name)
    
    # Construct new filename
    new_name = command.replace("original name", original_name)
    return f"{new_name}{ext}"


def rename_files(command: str, files: list, dry_run: bool = False) -> None:
    """Rename files based on the natural language command."""
    for file in files:
        if not os.path.exists(file):
            print(f"⚠️ File not found: {file}")
            continue
        new_name = parse_natural_language(command, file)
        if dry_run:
            print(f"[DRY RUN] {file} -> {new_name}")
        else:
            try:
                os.rename(file, new_name)
                print(f"✅ {file} -> {new_name}")
            except Exception as e:
                print(f"❌ Failed to rename {file}: {e}")


def main():
    parser = argparse.ArgumentParser(description="Natural Language File Renamer")
    parser.add_argument("command", help="Natural language command (e.g., 'today's date + original name')")
    parser.add_argument("files", nargs="+", help="Files to rename")
    parser.add_argument("--dry-run", action="store_true", help="Show what would be renamed without making changes")
    args = parser.parse_args()
    rename_files(args.command, args.files, args.dry_run)


if __name__ == "__main__":
    main()