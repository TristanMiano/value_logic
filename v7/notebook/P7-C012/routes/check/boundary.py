"""Descriptive threshold audit on the same selected rules, using the frozen simulator."""
from pathlib import Path
import importlib.util
import sys
import numpy as np

sys.dont_write_bytecode = True
SOURCE = Path(__file__).resolve().parents[1]/'port.py'
spec = importlib.util.spec_from_file_location('original_port', SOURCE)
port = importlib.util.module_from_spec(spec)
spec.loader.exec_module(port)
M = 24
PROB = [.10, .45]


def original(seed, n):
    """Inspect final *adopted* doses upon exit from the unmodified decision function."""
    d = port.career(seed, M, n)
    admin = port.replay(d, 60, port.draws(seed, M, 2048, PROB, 13))
    future = port.replay(d, 60, port.draws(seed, M, 4096, PROB, 57))
    got = {}
    def inspect(frame, event, arg):
        if frame.f_code is port.decide.__code__ and event == 'return':
            got.update({key: frame.f_locals[key] for key in ('via', 'last')})
    old = sys.getprofile()
    try:
        sys.setprofile(inspect)
        output = port.decide(d, 60, admin, future, PROB)
    finally:
        sys.setprofile(old)
    assert output['private'] == np.mean(got['last'] > .08)
    return d[:, None], got['via'], got['last']


def main():
    for n in (1, 4, 12):
        d, terms, value = [np.vstack(x) for x in zip(*(original(seed,n)
                           for seed in range(1164510, 1164550)))]
        ties = abs(value-.08) <= 1e-9
        strict = value > .08+1e-9
        # 25 n j > 120(n+1) tests n/(n+1) times j/60 > 2/25 exactly.
        assert np.array_equal(strict, 25*n*terms > 120*(n+1))
        assert np.array_equal(ties, 25*n*terms == 120*(n+1))
        print(n, 'uses: strict, ties, lower, archival (low/high signal counts)')
        for arr in (strict, ties, ~strict & ~ties, value > .08):
            print(int(arr.sum()), arr.sum(0).tolist(), arr.mean())
        print('Max absolute deviation from limiting d', np.max(abs(d-n/(n+1))))
        print('Changes assessed by float vs integer doses', (value < d).sum(), (terms < 60).sum())


if __name__ == '__main__':
    main()
