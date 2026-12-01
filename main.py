#!/usr/bin/env python3
"""Generate the recipe entry for 'One Pack, One Seriously Upgraded Bowl'.

Writes a single deterministic recipe text to <OUTPUT_DIR>/entry.txt
(default /output/entry.txt). Standard library only, no network access,
no reads outside this repository.
"""

import hashlib
import os
import sys

RECIPE = """Peanut-Lime Fire Noodles

One pack instant noodles (80 g). Broth: 1 tbsp peanut butter, 1 tsp soy sauce, 1 tsp chilli crisp, 1/2 lime. Protein: 60 g chicken. Veg: 40 g mushrooms, 50 g spinach. Egg: 1 egg. Top: 1 spring onion, 1 tsp sesame oil.

Boil 400 ml water, high heat, 2 minutes. Add noodles, cook 2 minutes on medium heat. Stir in sachet, peanut butter, and soy sauce; simmer 1 minute, low heat. Add chicken, mushrooms, and spinach; cook 1 minute, medium heat. Crack in the egg, cover, poach 90 seconds, low heat. Off heat, add lime juice and sesame oil, rest 30 seconds. Only now add chilli crisp on top, so it stays crunchy and the noodles stay the star.

Variations: swap chicken for 60 g tofu plus 1 tsp miso. Swap spinach for 50 g cabbage and 1 tsp rice vinegar.

Tips: undercook noodles by 1 minute so they stay springy. Add the egg last so its yolk stays gloriously runny. Add chilli crisp at the table, not in the pot, so it keeps its crackle."""

REQUIRED_MARKERS = (
    "One pack",
    "Broth:",
    "Protein:",
    "Veg:",
    "Egg:",
    "Top:",
    "high heat",
    "medium heat",
    "low heat",
    "Variations:",
    "Tips:",
)


def main() -> int:
    out_dir = os.environ.get("OUTPUT_DIR") or "/output"
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    data = RECIPE.encode("utf-8")
    if not 1 <= len(RECIPE) <= 1000:
        print(f"recipe length {len(RECIPE)} out of range 1-1000", file=sys.stderr)
        return 1
    for marker in REQUIRED_MARKERS:
        if marker not in RECIPE:
            print(f"missing required marker: {marker}", file=sys.stderr)
            return 1
    with open(path, "wb") as f:
        f.write(data)
    print(path)
    print(f"{len(RECIPE)} characters, {len(data)} bytes")
    print("sha256:", hashlib.sha256(data).hexdigest())
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
