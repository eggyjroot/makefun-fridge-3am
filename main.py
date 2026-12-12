"""Fridge G2b Dough Takeover final, approved by jroot 2026-12-13."""
import pathlib
import sys
payload = pathlib.Path(__file__).with_name("entry.png").read_bytes()
sys.stdout.buffer.write(payload)
