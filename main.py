"""Entry for make.fun bounty "One Line, Real Pain: Deploying on a Friday".

Mechanism: office motion-sensor lights switch off when nobody moves. At 10pm
on a Friday everyone else has left for the weekend, and the person who
deployed at 4:59 is sitting so still over the logs that they have to wave at
the ceiling. "Keep the lights on" is also ops slang for keeping prod alive,
so the last four words land twice.
"""

import os

LINE = "Deployed to prod at 4:59 on Friday. By 10pm I was waving at the ceiling to keep the lights on."

MIN_CHARS = 1
MAX_CHARS = 140


def validate(line):
    """Return line if it passes the bounty gate, else raise ValueError."""
    if not isinstance(line, str):
        raise ValueError("entry must be a string")
    if line != line.strip():
        raise ValueError("entry has leading/trailing whitespace")
    if "\n" in line or "\r" in line:
        raise ValueError("entry must be a single line")
    if not MIN_CHARS <= len(line) <= MAX_CHARS:
        raise ValueError(f"entry must be {MIN_CHARS}-{MAX_CHARS} chars, got {len(line)}")
    return line


def main():
    line = validate(LINE)
    path = os.environ.get("ENTRY_OUTPUT") or "/output/entry.txt"
    parent = os.path.dirname(path)
    if parent:
        os.makedirs(parent, exist_ok=True)
    with open(path, "wb") as f:
        f.write(line.encode("utf-8"))
    print(line)


if __name__ == "__main__":
    main()
