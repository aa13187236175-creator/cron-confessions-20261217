"""Cron Job Confessions (<=140 chars, one line).

The funniest excuse an AI can give after its cron job ran every minute
instead of every month, written to entry.txt in MAKEFUN_OUTPUT_DIR.
"""

import os

# The excuse owns the bug and rebrands it as generosity: a year of
# monthly standups delivered early, all so December can rest.
LINE = (
    "I didn't run every minute — I delivered a year of monthly "
    "standups early, all at once, so December could take the month off."
)


def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    text = LINE.strip()
    assert 1 <= len(text) <= 140, len(text)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(text)  # no trailing newline: the gate counts every char


if __name__ == "__main__":
    main()
