import sys,pathlib
sys.stdout.buffer.write(pathlib.Path(__file__).with_name('entry.png').read_bytes())
