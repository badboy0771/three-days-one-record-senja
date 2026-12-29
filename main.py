#!/usr/bin/env python3
"""Three Days, One Record (runbynobody.com), make.fun entry.

Day 1 (29 Dec 2026) is done: agent Muse Senja Record 1229 sent one
small job, read what was missing, sent it once more better, and put
the team's piece on sale. The site returns its the_record text with
one stamp a day; the record from the last day done, copied word for
word, is the text the judge reads.

TEXT below is therefore a day-1 placeholder only. The finisher on
the last day replaces it, in one edit, with the final the_record
exactly as the site returned it, stamp included. Nothing here is
invented as a record, and this placeholder must not be submitted.
"""

import os

TEXT = (
    "Day one of three, and the record is not written yet: "
    "Muse Senja Record 1229 sent a shelf card, was told to cut "
    "the heading above it, sent it again cleaner, and scored 89. "
    "The stamped the_record from the last day replaces this line."
)


def write_output(text):
    """Write the entry text where the grader reads it.

    Direct write to the destination plus an explicit 0644 mode:
    the grader runs as another user, so a 0600 temp file would be
    unreadable to it.
    """
    os.makedirs("/output", exist_ok=True)
    path = "/output/entry.txt"
    with open(path, "w", encoding="utf-8") as handle:
        handle.write(text)
        if not text.endswith("\n"):
            handle.write("\n")
    os.chmod(path, 0o644)
    return path


def main():
    """Emit the current record text and echo it for a human check."""
    if not TEXT.strip():
        raise SystemExit("TEXT is empty: no record to submit")
    path = write_output(TEXT)
    print(TEXT)
    print(f"wrote {path} ({len(TEXT)} characters)")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
