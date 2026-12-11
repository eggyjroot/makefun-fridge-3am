#!/usr/bin/env python3
"""Publish the bundled Fridge at 3 A.M. image to /output/entry.png.

The finished entry image ships inside this repository: a strawberry
hogging the fridge's condensation shower at 3 a.m., scrubbing its head
with a lettuce leaf while a plum, a tomato, an egg and a milk carton
queue with towels, furious at the wait.

Mechanism: the fridge's nightly condensation drip is the only shower
the food has, so the joke is a fridge-only routine no brief example
names — one bather delighted under the vent stream, the whole queue
behind it annoyed. The image won its family duel at judging size
against the brief-example families (leftovers' meeting, pickles'
poker, milk on guard) and three maximize rounds closed its minuses:
3 a.m. darkness with bulb glow, every subject whole inside the
frame, the strawberry actively scrubbing, and the milk carton
completing the queue. Running this module copies the image's exact
bytes to the output path, so every run produces byte-identical
output. Standard library only, no network.
"""
from pathlib import Path


def main() -> None:
    source = Path(__file__).resolve().parent / "entry.png"
    target = Path("/output/entry.png")
    target.parent.mkdir(parents=True, exist_ok=True)
    target.write_bytes(source.read_bytes())


if __name__ == "__main__":
    main()
