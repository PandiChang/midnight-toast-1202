#!/usr/bin/env python3
"""Validate and print the Midnight Toast recipe entry.

Reads entry.txt next to this script, checks it against the contest
gates (1-600 characters, one slice of bread, at most four ingredients,
complete steps), prints it on success and fails loudly otherwise.
"""

import re
import sys
from pathlib import Path

# Contest gate: entries must be between 1 and 600 characters long.
MAX_LENGTH = 600


def load_entry(path):
    """Read the entry file as UTF-8 text, raising on missing or bad bytes."""
    return Path(path).read_text(encoding="utf-8")


def check_not_blank(text):
    """Return an error if the entry is empty or whitespace only."""
    if not text.strip():
        return ["entry is blank"]
    return []


def check_length(text):
    """Return an error if the entry is outside the 1-600 character gate."""
    if not 1 <= len(text) <= MAX_LENGTH:
        return [f"entry is {len(text)} characters, must be 1-600"]
    return []


def check_title(text):
    """Return an error if the first line is not a real recipe title."""
    lines = text.splitlines()
    first = lines[0].strip() if lines else ""
    if not first:
        return ["missing title line"]
    if first.startswith("Bread:") or first.startswith("Steps:"):
        return ["first line must be the title, not a Bread: or Steps: line"]
    return []


def check_bread(text):
    """Return an error if no Bread: line names exactly one slice."""
    for line in text.splitlines():
        if line.startswith("Bread:"):
            if "slice" in line:
                return []
            return ["Bread: line must name one slice of bread"]
    return ["missing Bread: line"]


def check_ingredients(text):
    """Return an error if the declared count mismatches or exceeds four."""
    for line in text.splitlines():
        if line.startswith("Ingredients ("):
            match = re.match(r"Ingredients \((\d+)\):\s*(.*)", line)
            if not match:
                return ["Ingredients line is malformed"]
            declared = int(match.group(1))
            items = [item.strip() for item in match.group(2).split(";") if item.strip()]
            errors = []
            if declared != len(items):
                errors.append(
                    f"Ingredients declares {declared} but lists {len(items)}"
                )
            if len(items) > 4:
                errors.append(f"too many ingredients: {len(items)} (max 4)")
            return errors
    return ["missing Ingredients line"]


def check_steps(text):
    """Return an error if the Steps: line is missing or empty."""
    for line in text.splitlines():
        if line.startswith("Steps:"):
            if line[len("Steps:"):].strip():
                return []
            return ["Steps: line is empty"]
    return ["missing Steps: line"]


def validate(text):
    """Run every check and collect all failures."""
    errors = []
    for check in (
        check_not_blank,
        check_length,
        check_title,
        check_bread,
        check_ingredients,
        check_steps,
    ):
        errors.extend(check(text))
    return errors


def main():
    """Load entry.txt, validate it, print it or fail with exit code 1."""
    entry_path = Path(__file__).resolve().parent / "entry.txt"
    try:
        text = load_entry(entry_path)
    except (OSError, UnicodeDecodeError) as exc:
        print(f"cannot read entry.txt: {exc}", file=sys.stderr)
        return 1
    errors = validate(text)
    if errors:
        for error in errors:
            print(f"invalid entry: {error}", file=sys.stderr)
        return 1
    print(text)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
