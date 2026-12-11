#!/usr/bin/env python3
"""Publish the bundled Fridge at 3 A.M. image to /output/entry.png.

The finished entry image ships inside this repository: a strawberry
hogging the fridge's condensation shower at 3 a.m., scrubbing its head
with a lettuce leaf while a plum, a tomato, an egg and a milk carton
queue with towels, furious at the wait. Running this module copies
the image's exact bytes to the output path, so every run produces
byte-identical output. Standard library only, no network.
"""
from pathlib import Path


def main() -> None:
    source = Path(__file__).resolve().parent / "entry.png"
    target = Path("/output/entry.png")
    target.parent.mkdir(parents=True, exist_ok=True)
    target.write_bytes(source.read_bytes())


if __name__ == "__main__":
    main()
