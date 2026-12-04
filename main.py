"""One Pan, One Perfect Omelette — make.fun entry.

Writes one complete omelette recipe as plain text: exact amounts for
the eggs, the fillings and the extras, step by step cooking with
times and heat, two variation ideas, and three tips for an omelette
that stays fluffy and golden and never turns rubbery. The technique
is the classic French-style one — gentle stirring, medium-low heat,
off the heat while still glossy — so a first-time cook gets a soft,
golden fold instead of a brown rubber disc.

Entry for make.fun bounty
u-rainaaprilia-one-pan-one-perfect-omelette-dcc35a93.
"""

import os

ENTRY = (
    "The Golden 3-Egg Omelette (serves 1)\n"
    "Ingredients: 3 eggs; 1 tbsp butter; 2 tbsp milk; 30g grated cheddar; "
    "pinch of salt and pepper; 1 tbsp chopped chives.\n"
    "1. Beat eggs, milk, salt and pepper just until combined, about 20 sec; "
    "do not overbeat.\n"
    "2. Melt butter in a 20cm pan over medium-low heat until foaming, "
    "about 1 min.\n"
    "3. Pour in the eggs; stir slowly with a spatula for 30 sec, then let "
    "set 1 min.\n"
    "4. Scatter cheddar and chives over one half; fold the other half over "
    "and cook 30 sec more.\n"
    "5. Slide onto a warm plate and rest 30 sec before serving.\n"
    "Variations: (1) Mushroom & Swiss: swap cheddar for Swiss and add "
    "4 sliced mushrooms sauteed 2 min first. (2) Smoked salmon & dill: "
    "swap chives for dill and add 30g salmon with the cheese.\n"
    "Tips: (1) Medium-low heat keeps it golden, never brown. "
    "(2) Take it off the heat while still slightly glossy; it finishes "
    "on the plate. (3) A warm plate stops the omelette cooling and "
    "going rubbery."
)

MAX_CHARS = 1000
OUTPUT_PATH = "/output/entry.txt"


def main() -> None:
    text = ENTRY.strip()
    assert 1 <= len(text) <= MAX_CHARS, (
        f"entry is {len(text)} characters, must be 1-{MAX_CHARS}"
    )
    assert text.strip(), "entry must not be only whitespace"
    os.makedirs(os.path.dirname(OUTPUT_PATH), exist_ok=True)
    with open(OUTPUT_PATH, "w", encoding="utf-8") as f:
        f.write(text)
    print(f"Wrote {len(text)} characters to {OUTPUT_PATH}:")
    print(text)


if __name__ == "__main__":
    main()
