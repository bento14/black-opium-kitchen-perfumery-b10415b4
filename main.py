"""Kitchen Perfumery v2: staged-accord Black Opium-inspired recipe.

Writes the entry text to /output/entry.txt (gate: 1-1000 UTF-8
characters). Original home blend from the public notes only; not
the proprietary formula. V2 premise: build the dark coffee-vanilla
accord first, add florals second, and add the volatile pear and
pink pepper last, at 15% oils with coffee ahead of vanilla 3:2.
"""

import os

ENTRY = """Black Opium-Inspired Perfume, Staged Accord (30.0g, 15% oils)
Skin-safe oils, 0.1g scale, tare each time, dark spray bottle.
Day 0 dark accord: black coffee 1.5g, vanilla 1.0g, patchouli 0.3g, cedar 0.4g + perfumer's alcohol 12.0g. Cap, shake 1 minute, rest 48h cool/dark.
Day 2 florals: jasmine 0.4g, orange blossom 0.4g + alcohol 10.0g; shake gently.
Day 9 top last: pear 0.3g, pink pepper 0.2g + last alcohol 3.5g, so bright notes are not buried. Oils 4.5g + alcohol 25.5g = 30.0g.
Coffee:vanilla 3:2, together 56% of oils: bitter leads, vanilla warms, florals/pear checked, patchouli/cedar ground it — deep gourmand, not cafe or dessert.
Label date. Macerate to day 16, shaking every other day; strip-test, then cure undisturbed to day 21 before wearing.
Patch test: one spray, inner forearm, 24h; skip if red, itchy or burning. Off broken skin, out of eyes, away from flames; may stain pale fabric.
"""


def main():
    # Gate self-check: UTF-8 text, 1-1000 characters, not only space.
    assert 1 <= len(ENTRY) <= 1000 and ENTRY.strip()
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY)
    with open("/output/entry.txt", encoding="utf-8") as f:
        assert f.read() == ENTRY
    print(len(ENTRY))


if __name__ == "__main__":
    main()
