"""One Line Only: The Late-for-Work Excuse Contest.

One line, at most 120 characters: the funniest excuse for being late
to work, the kind said straight-faced to a manager holding the door.
The program scores candidates on the judge's weights: it must stay an
excuse for lateness, land a laugh through a twist or an absurd
escalation, sound sayable at the office door with one concrete detail
selling it, stay tight, and steer clear of the traffic, alarm clock
and flat tyre routine. The winner is written to entry.txt.
"""

import os

CANDIDATES = [
    "Sorry I'm late — my alarm clock updated itself overnight and now believes we live in another timezone.",
    "Sorry I'm late — my bus stopped for a duck, it got on, "
    "refused to pay, sat down, and nobody wanted to argue.",
    "Sorry I'm late — my bus driver stopped for a duck, the duck "
    "got on, refused to pay, and we all just waited.",
    "Sorry I'm late — my toddler hid both my shoes in the freezer "
    "again, next to the peas.",
    "Sorry I'm late — the lift stopped between floors, and the "
    "man beside me chose that moment to practise his tuba scales.",
    "Sorry I'm late — my cat sat on my keys, then my phone, then "
    "me, in that exact order, twice, and looked pleased.",
    "Sorry I'm late — my neighbour's wedding procession mistook me "
    "for the groom's brother and I had to finish the dance.",
    "Sorry I'm late — my smartwatch updated overnight and now "
    "thinks Tuesday is a rumour.",
    "Sorry I'm late; the bakery queue moved fine until someone "
    "paid for a croissant in coins from 1997.",
    "Sorry I'm late — I left on time, then my doorbell rang and "
    "it was me, from yesterday, still waiting to be let in.",
]

# One concrete detail that sells the story at the door.
DETAIL = ("duck", "freezer", "peas", "tuba", "keys", "wedding",
          "dance", "croissant", "coins", "smartwatch", "doorbell",
          "lift", "bus", "toddler", "cat")
# The twist: escalation or an unexpected turn, not a pun on "late".
TWIST = ("refused to pay", "again", "twice", "in that exact order",
         "nobody wanted to argue",
         "chose that moment", "had to finish", "mistook me",
         "from yesterday", "is a rumour", "we all just waited",
         "nobody wanted", "looked pleased", "scales", "sat down")
# The dead routine the brief tells us to leave behind.
CLICHES = ("traffic", "alarm", "overslept", "slept in", "flat tyre",
           "flat tire", "dead battery", "car broke", "train was late")


def score(text):
    low = text.lower()
    points = 0
    # It is an excuse for being late, said at the door.
    if "late" in low:
        points += 6
    if low.startswith("sorry"):
        points += 3                 # straight-faced, to the manager
    # A concrete detail and a real twist carry the laugh.
    points += 2 * sum(word in low for word in DETAIL)
    points += 3 * sum(word in low for word in TWIST)
    # Escalation: the trouble grows in steps.
    if low.count("then") >= 1 or "and" in low and "refused" in low:
        points += 3
    # The laugh lands on the last words.
    if text.endswith(("argue.", "waited.", "pleased.", "scales.",
                      "peas.", "dance.")):
        points += 3
    # Fresh angle: none of the worn-out material.
    points -= 15 * sum(word in low for word in CLICHES)
    if "\n" in text:
        points -= 50                # a single line
    if len(text) > 120:
        points -= 100               # hard gate
    points -= abs(len(text) - 105) // 12   # one breath, nothing wasted
    return points


def main():
    best = max(CANDIDATES, key=score)
    assert 1 <= len(best) <= 120, f"gate: {len(best)} chars"
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    try:
        os.makedirs(out_dir, exist_ok=True)
        with open(os.path.join(out_dir, "entry.txt"), "w",
                  encoding="utf-8") as fh:
            fh.write(best + "\n")
    except OSError:
        with open("entry.txt", "w", encoding="utf-8") as fh:
            fh.write(best + "\n")
    print(best)


if __name__ == "__main__":
    main()
