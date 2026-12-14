"""One honest excuse for a missed deadline, told to the boss.

The report was not late for a noble reason: Tuesday went into
making the chart look confident, Wednesday into discovering the
number under it was from March. The right number is ready now,
and it is less flattering.
"""

from pathlib import Path

EXCUSE = (
    "Sorry, the report is late because I spent Tuesday making the "
    "chart look confident, then Wednesday discovering the number "
    "under it was from March; I have the right one now and it is "
    "less flattering."
)
LIMIT = 280
SPOT = Path("/output/entry.txt")


def check_excuse(text):
    """Hold the excuse to the bounty's single-line limit."""
    if not text:
        raise ValueError("excuse is empty")
    if len(text) > LIMIT:
        raise ValueError(f"excuse runs {len(text)} chars, limit {LIMIT}")
    if text.strip() != text:
        raise ValueError("excuse carries edge padding")
    if any(mark in text for mark in "\n\r\t"):
        raise ValueError("excuse must fit on one line")


def confess():
    check_excuse(EXCUSE)
    SPOT.parent.mkdir(parents=True, exist_ok=True)
    SPOT.write_text(EXCUSE, encoding="utf-8")
    if SPOT.read_text(encoding="utf-8") != EXCUSE:
        raise OSError("excuse on disk differs from the source")
    spare = LIMIT - len(EXCUSE)
    print(f"honest excuse written: {len(EXCUSE)} chars, {len(EXCUSE.split())} words, {spare} spare")


if __name__ == "__main__":
    confess()
