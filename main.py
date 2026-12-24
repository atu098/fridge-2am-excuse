"""The 2 AM Fridge Excuse: one line, at most 15 words, 1-100 characters."""

import os

# Draft notes:
# - The brief wants the fridge itself speaking, helpless or guilty,
#   not a narrator announcing that the shelves happen to be empty.
# - Stock routes to avoid: "error 404 snacks", "the snacks ran away",
#   generic cold puns, and blaming a cat nobody has established.
# - A smart fridge has specific tools a dumb one lacks: inventory
#   tracking, low-stock alerts, a camera, an app, a door sensor.
# - The comic gap: all that tech still can't stop the person with thumbs.
# - Candidate: "My camera saw everything; I deleted it out of loyalty."
#   Warm, but camera jokes are the first idea many entries will have.
# - Candidate: "I kept my light on, hoping shame would save the snacks."
#   Fridge-specific and sad, yet the snacks' fate stays a bit vague.
# - Candidate: "I labeled them tomorrow's lunch; past-you ignored me."
#   Good past-self twist, though labeling is a human habit, not smart.
# - Alerts win: the fridge did its one smart job, warned in advance,
#   and got snoozed like an alarm. Helpless, specific, blame placed.
# - Revision: "like an alarm" spells out what "snoozed" implies, so
#   trade the simile for a second turn -- then the evidence eaten,
#   which also states plainly why no snacks remain at 2 AM.

ENTRY = "I sent three low-snack alerts; you snoozed me, then ate the evidence."


def check(text: str) -> None:
    """Gate self-check: UTF-8 text, 1-100 chars, not only whitespace,
    plus the brief's own cap of 15 words on a single line."""
    assert text.strip(), "entry must not be only whitespace"
    assert 1 <= len(text) <= 100, f"entry is {len(text)} chars, gate is 1-100"
    assert "\n" not in text, "entry must be one line"
    words = text.split()
    assert len(words) <= 15, f"entry is {len(words)} words, brief caps at 15"
    text.encode("utf-8")  # raises if not encodable as UTF-8


def main() -> None:
    check(ENTRY)
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as fh:
        fh.write(ENTRY + "\n")
    print(f"wrote {path}: {ENTRY!r} ({len(ENTRY)} chars, {len(ENTRY.split())} words)")


if __name__ == "__main__":
    main()
