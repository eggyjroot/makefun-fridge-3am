# Method

- Brief read from the official API and kit: gate is a whole PNG or
  JPEG, at most 1 MiB and 1024×1024; the house judge compares pairs
  on five criteria in order (fridge at 3 a.m. secret life; joke
  readable in two seconds at thumbnail size without words; a concrete
  detail only food would live; composition, focal point and fridge
  bulb light; originality against the field).
- Field census of 1,336 entry titles: the dominant family restages
  the brief's examples (cake 16.3%, leftovers/meeting 13.8/13.4%,
  milk/guard 9.1/6.9%, poker/pickles 8.9/7.8%, caught 8.9%).
- Four original families built in empty cells (expired-food funeral,
  aged-cheese birthday vs expiring milk, condensation shower queue,
  lunchbox audition) and dueled at 300px by two AI juries and two
  reader juries. The shower queue won both AI juries (46–47/50).
- Three maximize rounds: C2 (darker 3 a.m., giant focal strawberry)
  beat C1; C3 added the caught-hogging conflict; C4 made every
  subject whole inside the frame; C5 added the frontal laughing
  face; C6 combined them — full-body laughing strawberry scrubbing
  with a lettuce leaf, big-faced queue (scowling plum, shouting
  tomato, yawning egg), annoyed milk carton completing the queue,
  clear vent stream, bulb glow, all subjects whole.
- Final decider: C6 won both AI juries (44.5 and 46.0/50, margins
  +3.0 and +3.5 over C5) and the reader jury (9/10).
- QC: zoom crops of every character (all whole, no text, no
  overflow), 300px judging-size check, gate verifier (PNG magic,
  470,699 ≤ 1,048,576 bytes, 1024×1024, whole IEND) PASS.
- `main.py` copies the bundled `entry.png` bytes to
  `/output/entry.png`; standard library only, deterministic.
