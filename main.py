#!/usr/bin/env python3
"""The Seriously Upgraded Fried Rice Recipe.

Writes one complete fried rice recipe (arena champion C1: XO Fried Rice)
to entry.txt. Stdlib only, deterministic, no network, no randomness.
"""

import os

ENTRY = """XO Fried Rice
300 g cold overnight rice. Sauce: 2 tbsp XO sauce, 1 tbsp light soy, 1 tsp sesame oil. Protein: 80 g lap cheong, sliced, 60 g prawns. Vegetables: 60 g peas, 40 g diced carrot. Egg: 2. Aromatics: 3 garlic cloves, 1 tsp grated ginger, 2 spring onions.
1. Wok on max heat 1 min; 1 tbsp oil till it shimmers. Fry lap cheong 1 min till crisp.
2. Add garlic, ginger, prawns; fry 1 min till pink. Push aside; scramble eggs 30 sec.
3. Add rice and carrot; fry 2 min, pressing it down, rest 20 sec to char.
4. Drizzle sauce round the wok edge; toss 1 min on high. Fold in peas and spring onions off heat.
Variations: Swap prawns for 100 g diced ham. Swap XO for 1 tbsp chilli crisp + 1 tsp fish sauce.
Tips: 1. Cold overnight rice only; warm rice steams, clumps and goes soggy. 2. Sauce round the edge hits hot metal first and smokes, never soaking grains soggy. 3. Rest rice untouched 20 sec: that char is wok hei; non-stop stirring never smokes."""

# Gate: UTF-8 text, 1-1000 characters, not only whitespace.
assert 1 <= len(ENTRY) <= 1000, len(ENTRY)
assert ENTRY.strip(), "entry is blank"
# Completeness fence (9 points): base, sauce, protein, vegetables, egg,
# aromatics, timed steps with heat, two variations, three tips.
for marker in ("cold overnight rice", "Sauce:", "Protein:", "Vegetables:",
               "Egg: 2", "Aromatics:", "max heat", "Variations: Swap",
               "Tips: 1.", "wok hei", "soggy"):
    assert marker in ENTRY, marker


def main() -> None:
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(ENTRY)
    print(f"wrote {path} ({len(ENTRY)} chars)")


if __name__ == "__main__":
    main()
