"""Print the midnight toast recipe stored in entry.txt.

Checks the entry against the contest gate (UTF-8 text of 1 to 600
characters, not blank) and against the brief's shape (one slice of
bread, at most four pantry ingredients, and steps), then prints it;
any problem is reported on stderr with exit status 1.
"""

import re
import sys
from pathlib import Path

ENTRY_FILE = Path(__file__).with_name("entry.txt")
# The recipe lives beside this script, so no path setup is needed.
MIN_LENGTH = 1
MAX_LENGTH = 600
MAX_INGREDIENTS = 4

TITLE_LINE = re.compile(r"^\S.*$", re.MULTILINE)
BREAD_LINE = re.compile(r"^Bread:\s*(.+)$", re.MULTILINE)
INGREDIENTS_LINE = re.compile(r"^Ingredients \((\d+)\):\s*(.+)$", re.MULTILINE)
STEPS_LINE = re.compile(r"^Steps:\s*(.+)$", re.MULTILINE | re.DOTALL)


def load_entry(path):
    """Return the raw text of the entry file, decoded as UTF-8."""
    return path.read_text(encoding="utf-8")


def check_not_blank(text):
    """Return an error message if the entry is empty or only whitespace."""
    if not text.strip():
        return "entry is blank"
    return None


def check_length(text):
    """Return an error message if the entry length is out of range."""
    size = len(text)
    if size < MIN_LENGTH:
        return "entry is too short: %d characters" % size
    if size > MAX_LENGTH:
        return "entry is too long: %d characters (max %d)" % (size, MAX_LENGTH)
    return None


def check_title(text):
    """Return an error message if the recipe carries no title line."""
    first = text.strip().splitlines()[0] if text.strip() else ""
    if not TITLE_LINE.match(first) or first.startswith(("Bread:", "Steps:")):
        return "entry carries no title line"
    return None


def check_bread(text):
    """Return an error message if no single slice of bread is named."""
    match = BREAD_LINE.search(text)
    if match is None:
        return "entry names no bread slice"
    if "slice" not in match.group(1).lower():
        return "bread line does not name a slice"
    return None


def check_ingredients(text):
    """Return an error message if the pantry list breaks the cap."""
    match = INGREDIENTS_LINE.search(text)
    if match is None:
        return "entry lists no ingredients"
    declared = int(match.group(1))
    items = [item.strip() for item in match.group(2).split(";")]
    items = [item for item in items if item]
    if declared != len(items):
        return "ingredient count says %d but lists %d" % (declared, len(items))
    if len(items) > MAX_INGREDIENTS:
        return "too many ingredients: %d (max %d)" % (len(items), MAX_INGREDIENTS)
    return None


def check_steps(text):
    """Return an error message if the recipe gives no steps."""
    match = STEPS_LINE.search(text)
    if match is None or not match.group(1).strip():
        return "entry gives no steps"
    return None


def validate(text):
    """Run every check and return the first error found, or None."""
    checks = (check_not_blank, check_length, check_title, check_bread,
              check_ingredients, check_steps)
    for check in checks:
        problem = check(text)
        if problem is not None:
            return problem
    return None


def main():
    """Load, validate, and print the entry; return the exit status."""
    try:
        text = load_entry(ENTRY_FILE)
    except (OSError, UnicodeDecodeError) as exc:
        # A decode failure is a read failure too: the gate requires
        # UTF-8 text, so a non-UTF-8 entry.txt is reported the same way.
        print("cannot read %s: %s" % (ENTRY_FILE.name, exc), file=sys.stderr)
        return 1
    problem = validate(text)
    if problem is not None:
        print("invalid entry: %s" % problem, file=sys.stderr)
        return 1
    print(text)
    return 0


if __name__ == "__main__":
    sys.exit(main())
