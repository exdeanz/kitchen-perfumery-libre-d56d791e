"""Kitchen Perfumery: an inspired-by Libre recipe for one 10 ml bottle.

The recipe is assembled from its formula data (notes, grams, steps) and
written to MAKEFUN_OUTPUT_DIR/entry.txt (default "."). Stdlib only.
"""

import os

TITLE = "Libre, My Way \u2014 a 10 ml inspired-by blend"

# (heading, [(ingredient, grams), ...]) — oils only, in grams.
NOTES = [
    ("TOP", [
        ("lavender", "0.35"),
        ("mandarin", "0.30"),
        ("blackcurrant", "0.15"),
        ("petitgrain", "0.10"),
    ]),
    ("HEART", [
        ("lavender", "0.10"),
        ("orange blossom", "0.35"),
        ("jasmine", "0.25"),
    ]),
    ("BASE", [
        ("musk", "0.20"),
        ("vanilla", "0.20"),
        ("cedar", "0.12"),
        ("ambergris", "0.08"),
    ]),
]

CARRIER = ("perfumer's alcohol", "7.80")
OILS_TOTAL = "2.20"
BOTTLE_TOTAL = "10.00"

STEPS = [
    "Stir the top, heart and base oils together in a small glass bottle.",
    "Add the alcohol, cap, and shake for 30 seconds.",
    "Rest 2 weeks in a cool, dark place, shaking every few days.",
]

SAFETY = (
    "PATCH TEST: dab one drop on your inner arm "
    "and wait 24 hours before wearing it."
)


def render_notes():
    blocks = []
    for heading, items in NOTES:
        joined = ", ".join(f"{name} {grams} g" for name, grams in items)
        blocks.append(f"{heading}\n{joined}")
    return "\n\n".join(blocks)


def build_recipe():
    parts = [TITLE, "", render_notes(), ""]
    parts.append(f"CARRIER\n{CARRIER[0]} {CARRIER[1]} g")
    parts.append("")
    parts.append(
        f"TOTAL: {OILS_TOTAL} g oils + {CARRIER[1]} g alcohol "
        f"= {BOTTLE_TOTAL} g, one 10 ml bottle"
    )
    parts.append("")
    for i, step in enumerate(STEPS, 1):
        parts.append(f"{i}. {step}")
    parts.append("")
    parts.append(SAFETY)
    return "\n".join(parts) + "\n"


def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", ".")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as fh:
        fh.write(build_recipe())


if __name__ == "__main__":
    main()
