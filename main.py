#!/usr/bin/env python3
"""One Pan, One Perfect Omelette.

Writes one complete omelette recipe as plain text to /output/entry.txt.
Stdlib only, deterministic: the same bytes on every run.
"""

import os

ENTRY = """THE GOLDEN 3-EGG OMELETTE (serves 1, one 20 cm pan)

Beat 3 large eggs with 1 tbsp cold water, 1/8 tsp salt and a pinch of black pepper for 30 seconds, until streak-free. Melt 1 tbsp unsalted butter in the pan over medium heat until it foams and smells nutty, about 1 minute; swirl to coat. Pour in the eggs. Cook 20 seconds, then stir gently for 30 seconds on medium heat. When the top is still glossy, scatter 3 tbsp grated Gruyere and 1 tbsp snipped chives over one half, lower the heat to low and cook 30 seconds more. Fold, slide onto a warm plate and rest 30 seconds.

VARIATIONS: 1) Mushroom-miso: swap the cheese for 4 tbsp sauteed mushrooms with 1 tsp white miso. 2) Smoky tomato: add 3 tbsp diced tomato and 1/4 tsp smoked paprika to the eggs.

TIPS: 1) Cold water, not milk, makes steam that puffs the eggs. 2) Pull the pan off the heat while the centre still shines; it sets as it rests. 3) Never cook past golden: browned eggs are rubbery eggs.
"""


def main() -> None:
    text = ENTRY.strip() + "\n"
    # Gate: UTF-8 text of 1 to 1000 characters, not only white space.
    assert 1 <= len(text) <= 1000, f"entry is {len(text)} chars, must be 1-1000"
    assert text.strip(), "entry must not be only white space"
    out_dir = "/output"
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8",
              newline="\n") as f:
        f.write(text)


if __name__ == "__main__":
    main()
