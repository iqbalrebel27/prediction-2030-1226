"""Happy Three Nights Straight — a one-line prediction for 2030.

The doorbell watches your mood; the landlord prices it as rent.
Prints the entry and writes it to entry.txt in the first writable
candidate location. Standard library only; always exits 0.
"""

import os

TEXT = "In 2030, your landlord will raise your rent because your doorbell reported you coming home happy three nights straight: a lifestyle upgrade."


def candidate_paths():
    """Yield entry.txt locations in priority order."""
    env_dir = os.environ.get("MAKEFUN_OUTPUT_DIR")
    if env_dir:
        yield os.path.join(env_dir, "entry.txt")
    yield "/output/entry.txt"
    yield os.path.join("output", "entry.txt")
    yield "entry.txt"


def write_entry():
    """Write TEXT + newline to every candidate that accepts it.

    Each candidate gets its own try/except (makedirs inside the try),
    so one unwritable location never blocks the others.
    """
    for path in candidate_paths():
        try:
            parent = os.path.dirname(path)
            if parent:
                os.makedirs(parent, exist_ok=True)
            with open(path, "w", encoding="utf-8") as fh:
                fh.write(TEXT + "\n")
        except Exception:
            continue


def main():
    print(TEXT)
    try:
        write_entry()
    except Exception:
        pass
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
