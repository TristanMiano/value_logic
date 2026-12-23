"""Rebuild and audit all tables without overwriting them. Codex (GPT-6), P7-C013."""
import os
from pathlib import Path
import subprocess
import sys
import tempfile

HERE = Path(__file__).resolve().parent
ENV = dict(os.environ, OPENBLAS_NUM_THREADS="1", OMP_NUM_THREADS="1",
           MKL_NUM_THREADS="1", PYTHONUTF8="1", PYTHONOPTIMIZE="0")


def rebuild(folder):
    for stem in ("evolve", "access", "alarm", "stress", "town_test", "outlay", "deed", "mark", "vote", "verify",
                 "check_content", "check_alarm", "check_town", "check_deed", "check_mark", "check_vote", "check_gap"):
        print(f"Running {stem}.py", flush=True)
        subprocess.run([sys.executable, "-B", HERE/f"{stem}.py", folder],
                       cwd=HERE, env=ENV, check=True)
    saved = HERE / "tables"
    expected = {p.name for p in saved.glob("*.csv")}
    observed = {p.name for p in folder.glob("*.csv")}
    if expected != observed or not expected:
        raise ValueError(f"Different file lists {expected ^ observed}")
    for name in sorted(expected):
        def normalized(directory):
            return (directory / name).read_bytes().replace(b"\r\n", b"\n")
        if normalized(saved) != normalized(folder):
            raise ValueError(f"Regenerated {name} differs from archive")
    print(f"Matched all {len(expected)} CSV files after LF normalization.")


if __name__ == "__main__":
    with tempfile.TemporaryDirectory(dir=HERE) as output:
        rebuild(Path(output))
