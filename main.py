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


def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as fh:
        fh.write(LINE)


if __name__ == "__main__":
    main()
