#!/usr/bin/env python3
"""Publish the bundled Fridge at 3 A.M. image to /output/entry.png.

The finished entry image ships inside this repository: a forgotten slice of bread
at 3 a.m. whose green mold colony is throwing a party on its face —
one big mold leader cheering on top, smaller molds dancing around the
bread's happy grin — while a cheese wedge recoils and a milk carton
covers its mouth in disgust. This round-2 entry replaces round 1's
condensation-shower queue (#569/2,742) with the empty mold cell
(3 of 3,498 censused titles). Running this module copies the
image's exact bytes (448,672 of the 1,048,576 allowed) to the
output path, so every run produces byte-identical output.
Standard library only, no network.
"""
from pathlib import Path


def main() -> None:
    source = Path(__file__).resolve().parent / "entry.png"
    target = Path("/output/entry.png")
    target.parent.mkdir(parents=True, exist_ok=True)
    target.write_bytes(source.read_bytes())


if __name__ == "__main__":
    main()
