"""P7-C008. Retain the project's paired interval and table conventions."""
from pathlib import Path
import sys
import numpy as np

HOME = Path(__file__).resolve().parent
sys.path.append(str(HOME.parent / 'P7-C007'))
from support import child, grade, interval, save_means, stamp, table  # noqa: E402, F401


def check_finite(*arrays):
    for a in arrays:
        if not np.all(np.isfinite(a)):
            raise ArithmeticError("nonfinite array")
