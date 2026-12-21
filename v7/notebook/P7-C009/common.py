"""Shared paired-block and export conventions. P7-C009."""
from pathlib import Path
import sys
import numpy as np

HOME = Path(__file__).resolve().parent
sys.path.append(str(HOME.parent / 'P7-C008'))
from evidence import table, grade, child, interval, save_means, stamp, check_finite  # noqa: E402, F401


def register(tests, *spec):
    """Append individual contrasts in declaration order."""
    for label, arr, direction, target, *tail in spec:
        a = np.asarray(arr, float)
        assert a.ndim == 1 and np.isfinite(a).all(), label
        tests.append((label, a, direction, target, *tail))
