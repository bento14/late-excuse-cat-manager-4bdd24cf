"""Funniest excuse for being late to work, one line.

Setup is a concrete, pictureable cause (cat on the shoes); the
punchline promotes the cat into the workplace hierarchy, so the
excuse is ridiculous, believable, and harmless to say to a boss.
"""

import os

# Assembled in the order the judge reads it: apology, concrete cause,
# then the promotion punchline as the final words.
APOLOGY = "Sorry I'm late"
CAUSE = "my cat sat on my shoes"
PUNCHLINE = "promoted itself to my manager"
CHARACTER_CAP = 140


def entry():
    return f"{APOLOGY} — {CAUSE} and {PUNCHLINE}."


def main():
    LINE = entry()
    assert 1 <= len(LINE) <= CHARACTER_CAP, len(LINE)
    assert "\n" not in LINE and LINE.strip() == LINE
    assert LINE.endswith("manager.")
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as handle:
        handle.write(LINE)


if __name__ == "__main__":
    main()
