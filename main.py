"""The Seriously Upgraded Fried Rice Recipe -- make.fun entry.

Running it writes one complete fried rice recipe to /output/entry.txt:
exact amounts for the sauce, protein, vegetables, egg and aromatics,
step-by-step cooking with times and heat levels, two variation ideas,
and three tips for grains that stay separate, smoky and never soggy.
The recipe is one fixed string: nothing is read in, nothing is
generated at run time, so repeated runs produce byte-identical output.
"""

import os
import sys

RECIPE = (
    "SERIOUSLY UPGRADED FRIED RICE\n"
    "Cold day-old jasmine rice 400 g (3 cups). Sauce: 2 tbsp light soy, 1 tbsp "
    "dark soy, 1 tbsp oyster sauce, 1 tsp sesame oil, 1 tsp sugar, 1/2 tsp "
    "white pepper. Protein: 200 g chicken thigh in 1 tsp soy + "
    "1 tsp cornstarch. Veg: 100 g peas, 2 spring onions. Egg: 2, beaten. "
    "Aromatics: 4 garlic cloves, 1 tbsp ginger, 1 chilli.\n"
    "Heat a wok on HIGH till smoking, 2 min. Fry chicken in 2 tbsp oil, 3 min, "
    "remove. Scramble egg 30 sec, remove. Fry garlic, ginger, chilli 30 sec. "
    "Add rice; press and toss 3 min till grains jump and smell smoky. Pour "
    "sauce round the edge, toss 1 min. Return chicken and egg, add peas, toss "
    "2 min. Spring onions on top.\n"
    "VARIATIONS: Prawns (200 g, 2 min) instead of chicken. Or vegetarian: 150 g "
    "mushrooms + 100 g edamame, extra chilli.\n"
    "TIPS: Only cold day-old rice -- fresh rice steams and clumps. Keep the wok "
    "ripping hot and never crowd it, or it boils, not fries. Sauce round the "
    "edge, never on the rice, so it caramelises before soaking in."
)

LIMIT_CHARS = 1000


def main() -> int:
    """Check the recipe fits the competition cap, then write it out."""
    text = RECIPE
    if not text.strip() or len(text) > LIMIT_CHARS:
        print("recipe is %d chars, must be 1-%d" % (len(text), LIMIT_CHARS), file=sys.stderr)
        return 1
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="\n") as fh:
        fh.write(text)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
