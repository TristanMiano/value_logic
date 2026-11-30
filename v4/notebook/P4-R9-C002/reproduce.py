"""Run the finite W9 checks and optional analyses of the five public game archives."""

import argparse
from pathlib import Path
import subprocess
import sys


HERE = Path(__file__).resolve().parent
FINITE = ("board_rules", "choosing_a_contest", "selecting_rules", "workshop",
          "played_workshop", "orientations", "abstract_patterns")
ARCHIVAL = ("chess_archive", "cold_start", "known_opening")


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--archives", type=Path, help="Directory containing the five published PGN.ZST files")
    args = parser.parse_args()
    commands = [(name, ()) for name in FINITE]
    if args.archives:
        commands += [(name, (args.archives.resolve(),)) for name in ARCHIVAL]
    for name, inputs in commands:
        print(f"\n{name}", flush=True)
        subprocess.run([sys.executable, HERE / (name + ".py"), *inputs], cwd=HERE, check=True)
    print(f"Passed {len(commands)} W9 C002 programs")


if __name__ == "__main__":
    main()
