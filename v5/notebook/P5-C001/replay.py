"""Re-run P5-C001 calculators in fresh interpreters. See checks.md."""
import argparse
from pathlib import Path
import subprocess
import sys

HERE = Path(__file__).resolve().parent
LOCAL = """selection purchases records offer_checks offer_log benchmark
selection_pressure reversal_feedback trial_budget paired_learning panel_market
split_market validate_market delegation aging_test repeat_survey network_check
network_price network_test network_root private_stakes hidden_skills seller
division pricing_routes outcome_contract""".split()
WEATHER = "weather_panel weather_test weather_pool weather_defaults weather_width".split()
ITEMS = ["item_tasks", "item_choice"]


def main():
    p = argparse.ArgumentParser(description=__doc__)
    p.add_argument("--data", nargs=2, metavar=("ABILITY_CSV", "WEATHER_ZIP"),
                   help="include the two archive studies from local files")
    p.add_argument("--only", nargs="+", choices=LOCAL+WEATHER+ITEMS+["paired_prices"])
    args = p.parse_args()
    runs = {key: [] for key in LOCAL}
    if args.data:
        csv, archive = args.data
        runs.update({key: [archive] for key in WEATHER})
        runs.update({key: [csv] for key in ITEMS})
        runs["paired_prices"] = [csv, archive]
    selected = args.only or list(runs)
    if any(key not in runs for key in selected):
        p.error("pass --data with the two archive paths to include archive tests")
    failures = []
    for key in selected:
        print(f"RUN {key}", flush=True)
        result = subprocess.run([sys.executable, str(HERE/(key+".py")), *runs[key]])
        if result.returncode:
            failures.append((key, result.returncode))
        print(f"EXIT {key} {result.returncode}", flush=True)
    print("Programs run", len(selected), "nonzero exits", failures)
    return int(bool(failures))


if __name__ == "__main__":
    sys.exit(main())
