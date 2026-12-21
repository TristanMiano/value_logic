"""P7-C010. Reuse the paired block and rounding conventions."""
from pathlib import Path
import sys
import numpy as np

HOME = Path(__file__).resolve().parent
sys.path.append(str(HOME.parent/'P7-C008'))
from evidence import table, grade, interval, check_finite, stamp  # noqa: F401,E402


def random(key,*path):
    return np.random.default_rng([key,*path,65172])
