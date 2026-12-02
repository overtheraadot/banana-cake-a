#!/usr/bin/env python3
"""Golden Banana Pound Cake - make.fun "One Pound, One Perfect Banana Cake".

Writes the recipe to /output/entry.txt. The recipe is built on one pound
(454 g) each of flour, butter, sugar, eggs and very ripe bananas, with every
amount in pounds and grams, mixing and baking steps with times and
temperatures, two variations and three fail-proof tips. Deterministic:
same output on every run. Standard library only, no network, no input.
"""

import os

RECIPE = """Golden Banana Pound Cake
Cream 1 lb (454 g) butter with 1 lb (454 g) dark brown sugar 5 min until pale and fluffy. Beat in 9 large eggs (1 lb/454 g) one at a time, then 2 tsp vanilla. Mash 4 very ripe bananas (1 lb/454 g peeled) with a fork, leaving lumps; fold in. Sift in 1 lb (454 g) plain flour with 1 tsp baking soda, 1 tsp baking powder and 1 tsp salt; stir just until the streaks vanish. Top with halved bananas, cut side up. Scrape into a greased 10-inch tube pan; bake at 175°C (350°F) 65-75 min until a skewer comes out clean and the top springs back. Cool 15 min, turn out. Golden crust, tender crumb, banana in every bite.
Variations: fold in 150 g dark-chocolate chunks and toasted walnuts; swirl cream cheese through the middle before baking.
Tips: 1) Stop the moment the flour disappears - overmixing makes a tough, dry crumb. 2) Creaming a full 5 min traps the air that lifts the cake evenly. 3) Use bananas black all over - underripe ones stay bland, however much sugar you add."""

REQUIRED_BITS = (
    "1 lb (454 g) butter",
    "1 lb (454 g) dark brown sugar",
    "9 large eggs (1 lb/454 g)",
    "4 very ripe bananas (1 lb/454 g peeled)",
    "1 lb (454 g) plain flour",
    "175\u00b0C",
    "Variations:",
    "Tips:",
)


def check(text):
    assert text.strip(), "recipe must not be blank"
    assert 1 <= len(text) <= 1000, f"recipe is {len(text)} chars, gate is 1-1000"
    for bit in REQUIRED_BITS:
        assert bit in text, f"missing required part: {bit!r}"
    assert text.count("1 lb") >= 5, "all five pound ingredients must be present"


def main():
    check(RECIPE)
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8", newline="") as f:
        f.write(RECIPE)
    print(f"wrote /output/entry.txt ({len(RECIPE)} characters)")


if __name__ == "__main__":
    main()
