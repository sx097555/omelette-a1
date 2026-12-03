#!/usr/bin/env python3
"""One Pan, One Perfect Omelette — make.fun entry.

Writes the golden crispy-edge omelette recipe to /output/entry.txt:
exact amounts, timed steps with heat levels, two variations, and three
tips for a fluffy, golden omelette that never turns rubbery.
"""

import os

RECIPE = (
    "THE GOLDEN CRISPY-EDGE OMELETTE (1 serving, 10 min)\n"
    "\n"
    "Eggs: 3 large eggs, 1 tbsp cold water, 1/4 tsp salt, 1/4 tsp turmeric, pinch of pepper.\n"
    "Fat & filling: 1 tbsp butter, 1 tsp oil, 40g sharp cheddar (grated), 2 tbsp crispy shallots, 1 tbsp chives.\n"
    "1. Whisk eggs, water, salt, turmeric and pepper 20 sec until mixed.\n"
    "2. Heat a 20cm pan, medium-high, 1 min. Add butter and oil; when it foams, pour in eggs.\n"
    "3. Stir 20 sec, rest 30 sec until edges set.\n"
    "4. Top half with cheddar, shallots, chives; fold and slide out. Rest 30 sec.\n"
    "Variation 1 - Kimchi melt: swap cheddar for 40g mozzarella, shallots for 2 tbsp kimchi, squeezed dry.\n"
    "Variation 2 - Spanish tortilla: 80g cold potato slices + 30g chorizo go in before the eggs; skip cheese.\n"
    "Tips: (1) Cold water, not milk, makes steam that puffs the eggs. (2) Take it off the heat while the top still looks wet - it finishes on the plate, never rubbery. (3) Hot pan + foaming butter = golden outside; a cold pan makes pale, tough eggs."
)


def main():
    # The sealed gate accepts 1-1000 UTF-8 characters, not only whitespace.
    if not (1 <= len(RECIPE) <= 1000) or not RECIPE.strip():
        raise SystemExit("entry out of gate: %d chars" % len(RECIPE))
    out_dir = "/output" if os.path.isdir("/output") else "."
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(RECIPE)
    print(RECIPE)
    print("\n[%d chars -> %s]" % (len(RECIPE), path))


if __name__ == "__main__":
    main()
