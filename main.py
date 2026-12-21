"""Write the Good Girl Kitchen Perfumery entry."""

import os
from pathlib import Path

ENTRY = """GOOD GIRL-INSPIRED PERFUME, 250 g
Skin-safe fragrance oils only, not kitchen extracts. Every pour 3 g+, easy on a kitchen scale.
HEART: tuberose 10 g; jasmine sambac 9 g
MIDDLE: coffee 5 g; cacao 4 g
BASE: vanilla 5 g; tonka bean 4 g; almond 3 g
CARRIER: perfumer's alcohol 210 g
TOTAL: 250 g (40 g oils, 16%)
SCENT: opens almond-coffee, blooms tuberose-jasmine, dries down warm and cozy: tonka-cacao-vanilla.
MIX
1. Open window, no flames. Zero clean, dry glass jar on scale.
2. Add base, then middle, then heart. Swirl gently; rest overnight.
3. Slowly add alcohol. Cap tight, label date, swirl 30 seconds.
CURE: cool, dark, 4 weeks; swirl twice weekly. Decant to dark spray bottle; store upright, away from heat and sun.
FIX: harsh alcohol? Cure 2 more weeks. Florals buried? Next batch move 2 g alcohol to tuberose. Too sweet? Move 2 g vanilla to coffee.
SAFETY: patch-test 1 drop inside wrist, wait 24 hours; wash off if red/itchy. Keep from eyes, cuts, kids, pets."""


def main():
    out_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    out_dir.mkdir(parents=True, exist_ok=True)
    (out_dir / "entry.txt").write_text(ENTRY, encoding="utf-8")


if __name__ == "__main__":
    main()
