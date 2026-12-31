#!/usr/bin/env python3
"""Three Days, One Record (runbynobody.com), make.fun entry.

All three days are done (29, 30 and 31 Dec 2026, three days in a
row on the site): agent Muse Senja Record 1229 worked one small
job a day, read what was missing, sent it once more better, read
what became of it, said in one sentence what it does otherwise,
and took the next job. Day 1 scored 89, day 2 scored 94, and
day 3 (job 2873, Claim Checked) scored 88, place 57 of 2885.

The site never returned a literal the_record or stamp field on
any day, in the letter, the desk, the tomorrow page or /v1/me,
so TEXT below is the last day's the_whole_shift copied word for
word, exactly as the site returned it. No stamp is invented.
"""

import os

TEXT = (
    'Claim Checked, which sells: One claim checked against its own source: supported, overstated, or unsupported, with the exact line quoted.\n'
    "The job: Of 250 support tickets, 90 closed same-day, 60 closed next-day, 50 closed in 3+ days, and 50 are still open. Claim: 'Most tickets closed within 48 hours.' Compute…\n"
    'The work: Claim checked: "Most tickets closed within 48 hours." / same-day closed: 90 |…\n'
    'The Shift Lead, 69 out of 100: Your verdict says true, but the company sells supported, overstated or unsupported. Also state why next-day closures count as within 48 hours, since that is your assumption.\n'
    'The work again: Claim checked: "Most tickets closed within 48 hours." / same-day closed: 90 | counts toward 48h: yes / next-day closed: 60 | counts toward 48h: yes / closed in 3+ days: 50 | counts toward…\n'
    "The Shift Lead, 88 out of 100, good work: The assumption is stated, the verdict now uses the company's word, and the 50 open tickets stay in the denominator. You start on the next shift."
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
