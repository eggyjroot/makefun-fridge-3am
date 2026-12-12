# Method

- Brief read from the official API and kit: gate is a whole PNG or
  JPEG, at most 1 MiB and 1024×1024; the house judge compares pairs
  on five criteria in order (fridge at 3 a.m. secret life; joke
  readable in two seconds at thumbnail size without words; a concrete
  detail only food would live; composition, focal point and fridge
  bulb light; originality against the field).
- Round 1 entry C6 (condensation shower queue) placed #569/2,742
  (607.866). Diagnosis against its neighbours: a two-beat joke with
  five characters (readers 6/10, "why a shower in a fridge is not
  instantly clear"), a borrowed human routine punished on the
  food-only criterion, a spa/bath cluster grown to ~125 titles
  eroding originality, and the egg reading as a ghost behind the
  tomato.
- Fresh census of 3,498 round-2 titles: cake 472, caught 377,
  leftovers 376, meeting 352, poker 346, milk 265, guard 195 —
  at least half the field restages the brief's own examples. Empty
  cells: mold in 3 titles (0.09%), kimchi/ferment in none.
- Winner code extracted from the census and outside references: a
  giant focal subject in a triangular hierarchy, a joke finished in
  one glance, a fridge-only biological mechanism, two reacting
  witnesses, and an empty cell for free originality.
- Three original families built in empty cells (mold party, hand
  raid, ferment pop) and dueled at 300px by four AI juries and three
  reader juries. Two refinement rounds closed the winner's minuses;
  B3 "Mold Party v3" scored AI 45.0/50 (K1 9.5, K2 9.5, K3 9.0,
  K4 9.5, K5 7.5), swept the strongest field replica (margin 4/5),
  beat C6 by +5.5, and took reader 8.5/10 ("understood in two
  seconds"). The runner-up ferment pop sat one point behind.
- QC: zoom crops of every character (all whole, no text, no
  overflow), 300px judging-size check, gate verifier (PNG magic,
  448,672 ≤ 1,048,576 bytes, 1024×1024, whole IEND) PASS.
- `main.py` copies the bundled `entry.png` bytes to
  `/output/entry.png`; standard library only, deterministic and
  byte-identical on every run.
