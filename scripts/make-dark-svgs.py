#!/usr/bin/env python3
"""Write dark-mode copies of the two illustrations by swapping their palette.

    python3 scripts/make-dark-svgs.py

Reads assets/palma-map.svg and assets/cws-building.svg and writes
assets/palma-map-dark.svg and assets/cws-building-dark.svg. Rerun after
regenerating either illustration.
"""
import re
from pathlib import Path

ASSETS = Path(__file__).resolve().parent.parent / "assets"

# Light color -> dark color. Backgrounds become the dark card surface,
# line work becomes light, and the brick and land keep their warmth.
SHARED = {
    "#1F4E5F": "#A9CDD6",  # line work / ink teal
    "#16303A": "#E8F0F1",  # dark text
    "#3E5660": "#B4C7CC",  # muted text
    "#2F6B7A": "#8DC0CC",  # labels
}
MAPS = {
    "palma-map": {
        **SHARED,
        "#F6F2EA": "#17323D",  # page background
        "#E3EEF0": "#1A3946",  # sea
        "#EDE2CC": "#3B5A60",  # land
        "#FFFFFF": "#17323D",  # inset background / halo
    },
    "cws-building": {
        **SHARED,
        "#E3EEF0": "#17323D",  # sky
        "#DCE8EA": "#24495A",  # window glass
        "#D3B68C": "#8C6F4E",  # brick
        "#EFE6D3": "#B5A584",  # stone trim
        "#E4CFAE": "#9C8462",  # brick highlight
        "#9DB08E": "#5F7A5A",  # trees
    },
}

for name, palette in MAPS.items():
    svg = (ASSETS / f"{name}.svg").read_text()
    pattern = re.compile("|".join(re.escape(k) for k in palette), re.IGNORECASE)
    dark = pattern.sub(lambda m: palette[m.group(0).upper()], svg)
    (ASSETS / f"{name}-dark.svg").write_text(dark)
    print(f"wrote assets/{name}-dark.svg")
