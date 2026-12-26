"""Kitchen Perfumery: an inspired-by Black Opium recipe in grams.

Writes the entry text to /output/entry.txt (the bounty gate allows
1-1000 UTF-8 characters). Original home blend from the public notes
only; not the proprietary formula.
"""

import os

ENTRY = """Black Opium-Inspired Kitchen Perfume (30.0g, extrait strength)
Use skin-safe fragrance oils/absolutes and a 0.1g scale. Warm thick coffee/vanilla bottles in your hands; weigh into a dark glass spray bottle, tare after each oil:
Base: patchouli 0.4g, cedar 0.4g
Heart: black coffee 1.6g, vanilla 1.4g, jasmine 0.6g, orange blossom 0.5g
Top: pear 0.4g, pink pepper 0.3g
Oils total 5.6g: coffee leads vanilla, so bitter stays ahead of sweet and the blend reads deep gourmand, not cafe or dessert. Add perfumer's alcohol 24.4g (30.0g total), cap, and shake 1 minute until clear.
Label with the date. Macerate 21 days cool and dark, shaking daily for week 1, then leave undisturbed to cure the final 7 days; shake before first spray.
Patch test first: one dab on the inner forearm, wait 24 hours; do not wear it if skin turns red, itchy or burning. Keep off broken skin and out of eyes, away from flames; dark coffee/vanilla oils may stain pale fabric.
"""


def main():
    # Gate self-check: UTF-8 text, 1-1000 characters, not only space.
    assert 1 <= len(ENTRY) <= 1000 and ENTRY.strip()
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY)
    with open("/output/entry.txt", encoding="utf-8") as f:
        assert f.read() == ENTRY


if __name__ == "__main__":
    main()
