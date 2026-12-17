"""Iced Matcha Latte in Grams entry.

One short recipe, everything weighed: 3 g matcha whisked with 60 g
water at 80°C, 10 g maple syrup, layered over ice and 150 g milk.
The tip matters most: boiling water makes matcha bitter.
"""

import os

LINE = (
    "Iced Matcha Latte: Sift 3 g matcha into a bowl. Add 60 g water "
    "at 80°C and whisk until smooth and frothy. Stir in 10 g maple "
    "syrup. Fill a glass with ice, pour in 150 g milk, then slowly "
    "layer the matcha on top. Tip: Don’t use boiling water—it makes "
    "matcha bitter."
)


LIMIT = 500
# Every weighed ingredient the brief asks for, so a future edit cannot
# silently drop one and still ship.
REQUIRED = ("3 g matcha", "60 g water", "80°C", "10 g maple syrup",
            "150 g milk", "ice", "whisk", "layer")


def check(line):
    # Gate is 1-500 UTF-8 characters, not only whitespace. The recipe as
    # shipped is 264 characters; refuse blank, multi-line, over-cap, or
    # missing an ingredient/step rather than scoring zero or losing on
    # the brief.
    if not line.strip() or "\n" in line or "\r" in line:
        raise ValueError("recipe must be one non-blank block")
    if len(line) > LIMIT:
        raise ValueError(f"recipe is {len(line)} chars, over {LIMIT}")
    missing = [item for item in REQUIRED if item not in line]
    if missing:
        raise ValueError(f"recipe is missing: {', '.join(missing)}")


def main():
    check(LINE)
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as fh:
        fh.write(LINE)


if __name__ == "__main__":
    main()
