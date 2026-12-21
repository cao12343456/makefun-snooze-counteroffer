"""Write the snooze excuse entry to entry.txt in the output directory."""

import os

ENTRY = "I didn't hit snooze nine times; I was giving my dreams a chance to file a counteroffer."


def output_dir():
    # Prefer the grader's /output, fall back to a local output/ folder.
    for candidate in ("/output", "output"):
        try:
            os.makedirs(candidate, exist_ok=True)
            return candidate
        except OSError:
            continue
    raise OSError("no writable output directory")


def main():
    path = os.path.join(output_dir(), "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
