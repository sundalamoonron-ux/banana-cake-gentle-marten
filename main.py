#!/usr/bin/env python3
"""One Pound, One Perfect Banana Cake -- make.fun entry (program/v1).

Deterministic, no network, no secrets: writes a classic banana cake
recipe (1 lb each of flour, butter, sugar, eggs and very ripe bananas)
to /output/entry.txt, inside the 1000-character gate.
"""

import os

RECIPE = """ONE POUND BANANA CAKE, the bakery classic.

You need, 1 lb (454 g) each: self-raising flour, softened butter, caster sugar, eggs (about 5, beaten), very ripe black-spotted bananas (about 4, mashed), plus 1 tsp baking powder and a pinch of salt.

1. Heat oven to 180C (350F); butter and line a 23 cm tin.
2. Cream butter and sugar 3 minutes until pale and fluffy.
3. Beat in eggs a little at a time, then fold in the bananas.
4. Fold in flour, baking powder and salt until just combined.
5. Bake 55-60 minutes until golden and risen; a skewer comes out clean. Cool 10 minutes in the tin, then on a rack.

VARIATIONS: Chocolate swirl -- fold in 100 g dark chocolate chips. Pecan crumble -- scatter pecans and brown sugar on top before baking.

TIPS: Moist crumb -- use almost-black bananas; their sugars keep the crumb damp. Even rise -- cream butter and sugar fully; never over-mix once the flour is in. Banana flavour -- mash with a fork, not a blender, and add vanilla so the banana shines."""


def main() -> None:
    out = os.environ.get("OUTPUT_PATH", "/output/entry.txt")
    parent = os.path.dirname(out)
    if parent:
        os.makedirs(parent, exist_ok=True)
    text = RECIPE.strip() + "\n"
    with open(out, "w", encoding="utf-8") as f:
        f.write(text)
    print(f"wrote {len(text)} characters to {out}")


if __name__ == "__main__":
    main()
