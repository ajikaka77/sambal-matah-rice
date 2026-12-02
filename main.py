#!/usr/bin/env python3
"""The Seriously Upgraded Fried Rice Recipe - make.fun entry.

Writes the final recipe text to entry.txt in MAKEFUN_OUTPUT_DIR if set,
otherwise in this file's own directory.
"""

import os
import sys

RECIPE = """SAMBAL MATAH BUTTER FRIED RICE (serves 2)
Sauce: 2 tbsp kecap manis, 1 tbsp light soy, 1 tsp fish sauce, 1/2 tsp white pepper, 1 tsp toasted sesame oil.
Protein: 150 g chicken thigh sliced thin, marinated 10 min in 1 tsp soy + 1/2 tsp cornstarch.
Vegetables: 2 shallots, 3 garlic cloves, 2 bird's-eye chilies (all thinly sliced raw = the sambal matah), 100 g peas, 2 spring onions.
Egg: 2 eggs, beaten.
Fat & aromatics: 3 tbsp butter, 1 tbsp neutral oil, 1 tsp toasted shrimp paste (terasi).
Rice: 300 g day-old cooked rice, grains broken apart with wet hands.
Steps: 1. Wok on high heat until it just smokes; add oil + terasi, 20 s. 2. Chicken in one layer, 90 s until just white, push aside. 3. Butter in, then peas, 45 s. 4. Rice in, press flat 30 s untouched for wok-smoke, then toss 2 min on max heat. 5. Sauce poured around the hot wok rim (it caramelizes on contact), toss 60 s. 6. Eggs into the center, scramble 45 s, fold through. 7. Off heat: raw sambal matah + spring onions on top, toss once, serve.
Variation A (salted-egg): swap the sauce for 1 mashed cooked salted-egg yolk fried in 1 tbsp butter + 1 tbsp milk.
Variation B (vegetarian): 150 g crispy fried tempeh cubes instead of chicken, fish sauce out, 1 tsp mushroom powder in.
Tips: (1) only day-old rice - fresh rice steams and clumps; (2) max heat, small batches - crowding the wok makes it soggy; (3) sauce hits the wok rim, never the rice, for the smoky caramel edge."""


def output_dir():
    """Resolve output directory: MAKEFUN_OUTPUT_DIR if set, else repo root."""
    env = os.environ.get("MAKEFUN_OUTPUT_DIR", "").strip()
    if env:
        return os.path.abspath(env)
    return os.path.dirname(os.path.abspath(__file__))


def main():
    out_dir = output_dir()
    # Ensure the target directory exists before writing entry.txt.
    os.makedirs(out_dir, exist_ok=True)
    out_path = os.path.join(out_dir, "entry.txt")
    with open(out_path, "w", encoding="utf-8") as f:
        f.write(RECIPE)
        f.write("\n")
    print("wrote", out_path)
    return 0


if __name__ == "__main__":
    sys.exit(main())
