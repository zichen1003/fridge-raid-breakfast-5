#!/usr/bin/env python3
"""Fridge Raid Breakfast: The $5 Student Recipe Contest.

Writes one complete recipe to /output/entry.txt (or $MAKEFUN_OUTPUT_DIR
when set). Standard library only, no network, fully deterministic.
"""

import os
import stat

ENTRY = """The Fridge-Raid Sunrise Skillet
10 minutes, one pan, about $2, ~40g protein.

Ingredients (serves 1)
- 2 eggs
- 40g rolled oats
- 100g Greek yogurt
- 1 slice bread
- 30g cheddar, grated
- 50g frozen peas
- 1 tsp oil, chilli flakes, salt & pepper

Steps
1. Heat the oil in a pan over medium heat. Toast the bread 1 minute a side; set aside.
2. Add the peas and oats with 2 tbsp water, stir once so the oats don't catch, and cook 2 minutes until the peas pop bright and the oats soften.
3. Beat the eggs with half the yogurt, salt, pepper and chilli flakes.
4. Pour the eggs in, scatter over the cheddar, and stir slowly about 2 minutes until just set and creamy.
5. Pile onto the toast, dollop the rest of the yogurt on top, and add more chilli flakes. Eat at once.

Tips: swap peas for any frozen veg or spinach; no cheddar? A spoonful of yogurt in the eggs keeps them creamy.

Protein per serving: eggs 12g + yogurt 10g + cheddar 8g + oats 5g + bread 4g + peas 3g = ~40g."""


def main() -> None:
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="\n") as f:
        f.write(ENTRY + "\n")
    os.chmod(path, 0o644)
    print(f"Wrote {path}: {len(ENTRY)} characters")


if __name__ == "__main__":
    main()
