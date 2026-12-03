#!/usr/bin/env python3
"""Golden Pan Breakfast Stack.

Writes one complete 10-minute, high-protein student breakfast recipe
to entry.txt in the output directory: $MAKEFUN_OUTPUT_DIR when the
grader sets it, /output otherwise. Pure Python standard library,
deterministic: the same recipe text is written on every run.
"""

import os

ENTRY = (
    "Golden Pan Breakfast Stack \u2014 10 minutes, 1 pan\n"
    "\n"
    "Ingredients (1 serving):\n"
    "- 2 eggs\n"
    "- 2 slices bread\n"
    "- 100 g Greek yogurt\n"
    "- 1 handful (about 60 g) frozen spinach\n"
    "- 30 g grated cheddar\n"
    "- 1 tsp oil, 1 pinch salt, 1 pinch black pepper, 1 pinch paprika\n"
    "\n"
    "Steps:\n"
    "1. Heat the oil in a pan on medium heat. Add the frozen spinach "
    "and cook 2 minutes until soft, then season with salt, pepper "
    "and paprika.\n"
    "2. Push the spinach to one side. Crack in the eggs and scramble "
    "gently for 2 minutes until just set and creamy.\n"
    "3. Toast the bread \u2014 in the pan beside the eggs or in a toaster "
    "\u2014 until golden and crisp.\n"
    "4. Spread half the yogurt on each slice, pile on the spinach and "
    "eggs, and scatter the cheddar on top so it melts.\n"
    "5. Eat at once, while the toast is still crisp and the cheese "
    "is soft.\n"
    "\n"
    "Protein: about 35 g per serving."
)

OUTPUT_DIR = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")


def main() -> None:
    os.makedirs(OUTPUT_DIR, exist_ok=True)
    with open(os.path.join(OUTPUT_DIR, "entry.txt"), "w", encoding="utf-8", newline="\n") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
