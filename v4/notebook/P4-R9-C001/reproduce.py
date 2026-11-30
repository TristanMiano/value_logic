"""Run the W9 finite checks and, with --data, the archived-data analyses."""

from argparse import ArgumentParser
from pathlib import Path
import subprocess
import sys


HERE = Path(__file__).resolve().parent
FINITE = """
agreement ancestry assays buying_a_view buying_truthful_choices by_question colonies displace
exposure formed_or_revealed generators learning_paths lineages news order_checks origins panel_choices
pattern_edits pattern_risk patterns pressure pressure_envelope public_retraining requirements return_tests
seeing_patterns thermal_goods thermal_panels three_goods torch_retraining turn_order voluntary_edits
whose_basin workshop worst_viewer
""".split()

DATA = {
    "cue_history": ("cues",),
    "decision_rights": (".",),
    "drums": ("percussion.rda",),
    "early_info": ("information/Data_market_task.mat",),
    "factual_history": (".",),
    "financing_news": ("posted",),
    "formation": ("handednessWingFoldingData.mat",),
    "labels": ("WCS-Data-20110316.zip",),
    "migration": ("immigration_solves.rda",),
    "mixed_codes": ("WCS-Data-20110316.zip",),
    "opposite_news": ("information/Data_market_task.mat",),
    "posted_fine": ("fine.pdf",),
    "posted_prices": ("posted",),
    "price_cutoffs": ("posted",),
    "rhythm_targets": ("rhythm_main.zip",),
    "rhythms": ("rhythm_main.zip",),
    "roster_pressure": ("immigration_solves.rda", "immigration_birds.rda"),
    "sound_labels": ("web_raw_trials.csv",),
    "taste_screen": ("posted",),
    "transfer_labels": ("WCS-Data-20110316.zip",),
}


def main():
    parser = ArgumentParser(description=__doc__)
    parser.add_argument("--data", type=Path, help="Directory prepared as described in reproduce.md")
    parser.add_argument("--verbose", action="store_true", help="Print each program's full output")
    args = parser.parse_args()
    commands = [(name, ()) for name in FINITE]
    if args.data:
        root = args.data.resolve()
        commands.extend((name, tuple(root/p for p in inputs)) for name, inputs in DATA.items())
    for name, inputs in commands:
        run = subprocess.run([sys.executable, HERE/(name+".py"), *inputs], cwd=HERE,
                             stdout=subprocess.PIPE, stderr=subprocess.STDOUT)
        if args.verbose or run.returncode:
            sys.stdout.buffer.write(run.stdout)
        if run.returncode:
            raise SystemExit(f"{name} failed with exit code {run.returncode}")
        print(f"PASS {name}", flush=True)
    print(f"Passed {len(commands)} W9 programs")


if __name__ == "__main__":
    main()
