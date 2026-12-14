"""One tiny holiday for today, in at most 140 characters.

Drafts written for this entry, then culled:
- Pocket-Note Day: hide a kind note in a coat pocket for the
  next cold morning to find. Warm, but the payoff is tomorrow,
  and today deserves the celebration itself.
- Second-Best Mug Day: give your favourite mug the day off and
  toast the runner-up that never complains. Sweet, a bit static.
- Borrowed Sunlight Day: stand in the last patch of sun until
  it leaves. Lovely in June; in December it may never arrive.
- Houseplant Thank-You Day: water one plant slowly and thank
  it by name. Gentle, but half the field will thank a plant.
- Spoon Parade Day: march once around your kitchen, spoon
  held high, saluting the kettle as you pass.

The parade survived every cut. It is a picture you can see at
once, it asks for nothing you do not already own, and doing it
takes twenty seconds that will feel faintly, happily absurd.
A holiday should change the day a little; this one does.

Second draft: a parade with no music is just walking in a
circle, so the celebrant now hums their own fanfare. That one
detail turns a stroll into a ceremony, and it is the part
people will actually remember doing.

Third draft: tightened the march and spent the saved words on
"Spectators optional." It lowers the stakes to zero, welcomes
anyone watching from the doorway, and lands as the last beat
instead of explaining why the parade is funny.
"""

import os
import sys

HOLIDAY = (
    "Spoon Parade Day: march round your kitchen, spoon held high, "
    "humming your own fanfare, saluting the kettle. Spectators optional."
)

LIMIT = 140
TARGET = "/output/entry.txt"


def check(text):
    if not text.strip():
        raise ValueError("the holiday came out blank")
    if len(text) > LIMIT:
        raise ValueError(f"{len(text)} characters; the cap is {LIMIT}")
    if "\n" in text or "\r" in text:
        raise ValueError("one line means one line")
    text.encode("utf-8")


def main():
    check(HOLIDAY)
    os.makedirs(os.path.dirname(TARGET), exist_ok=True)
    with open(TARGET, "w", encoding="utf-8") as handle:
        handle.write(HOLIDAY)
    with open(TARGET, encoding="utf-8") as handle:
        written = handle.read()
    if written != HOLIDAY:
        raise ValueError("what landed on disk is not the chosen holiday")
    check(written)
    print(f"{TARGET}: {len(written)} of {LIMIT} characters")
    print(written)


if __name__ == "__main__":
    try:
        main()
    except ValueError as problem:
        print(f"bad entry: {problem}", file=sys.stderr)
        raise SystemExit(1)
