import random


def read_data(file_path):
    """Return one random nonblank line with surrounding whitespace removed."""
    with open(file_path, "r", encoding="utf-8-sig") as file:
        entries = [line.strip() for line in file]

    choices = [entry for entry in entries if entry]
    if not choices:
        raise ValueError(f"No entries found in {file_path}")
    return random.choice(choices)
