#!/usr/bin/env python3
"""Baccarat Rouge 540: Write the Home Recipe.

Writes the DIY home recipe (an original inspired-by blend built from the
public notes: saffron and jasmine on top, amberwood and ambergris in the
heart, fir balsam, cedar, sugar cane, ambroxan and oakmoss in the base)
to /output/entry.txt.
"""

import os
import sys

# Drop counts per layer, as stated in the recipe text. They must add up to
# the 40 drops of concentrate the recipe blends: base 3+4+5+5+3 = 20,
# heart 6+4 = 10, top 4+6 = 10. 40 drops is about 2 mL, so 2 mL in a
# 10 mL bottle is the 20% extrait the recipe claims.
LAYERS = {
    "base": {"oakmoss": 3, "ambroxan": 4, "cedar": 5, "fir balsam": 5, "sugar cane": 3},
    "heart": {"amberwood": 6, "ambergris": 4},
    "top": {"saffron": 4, "jasmine": 6},
}
TOTAL_DROPS = 40
GATE_MIN, GATE_MAX = 1, 1000


def validate():
    total = sum(sum(layer.values()) for layer in LAYERS.values())
    if total != TOTAL_DROPS:
        print(f"drop math broken: layers add to {total}, recipe says {TOTAL_DROPS}", file=sys.stderr)
        return False
    if not (GATE_MIN <= len(RECIPE) <= GATE_MAX):
        print(f"entry is {len(RECIPE)} chars, gate is {GATE_MIN}-{GATE_MAX}", file=sys.stderr)
        return False
    return True


RECIPE = """Baccarat Rouge 540 at home — 10 mL, 20% extrait.
Buy from a perfumery supplier online: perfumer's alcohol, saffron absolute, jasmine absolute, amberwood oil, ambergris tincture, fir balsam absolute, cedarwood oil, ambroxan 10%, sugar-cane absolute, oakmoss absolute 10%.
Blend 40 drops concentrate, base first: oakmoss 3, ambroxan 4, cedar 5, fir balsam 5, sugar cane 3. Then heart: amberwood 6, ambergris 4. Then top: saffron 4, jasmine 6. Swirl after each layer; rest 10 minutes between layers.
Add 8 mL perfumer's alcohol. Shake, seal, macerate 4 weeks in a cool dark cupboard; shake daily the first week. Strain through a coffee filter if cloudy.
Wear: 1–2 sprays on pulse points — wrists, neck. It blooms warm and sweet, drying down to saffron-amber. Store upright, cool and dark; use within 12 months. Ready when the alcohol edge is gone and a test strip smells round."""


def main():
    if not validate():
        sys.exit(1)
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(RECIPE)


if __name__ == "__main__":
    main()
