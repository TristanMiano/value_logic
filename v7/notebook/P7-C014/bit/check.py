"""Boundary, formula and paired life checks. Use the same examples as the study."""
import numpy as np
from market import evaluate, branch, future, FLIP
from college import L, E, M, stream, ballots


def check():
    for j in range(1,151):
        gain = j / 100
        for i in range(101):
            error = i / 200
            p = branch(gain, error)
            _, bid, _ = evaluate(p, gain, error, FLIP)
            assert abs(p-bid.clip(0,1)).max() < 1e-10
    for p in (np.array([.32,.05]), np.array([.45,.25])):
        for state in ([1,1], [1,0], [0,1], [0,0]):
            yes = np.array(state, bool)
            b = np.array(ballots(p, yes, .01))
            test = np.array([stream(i, p, yes, .01, 1234, 200000) for i in range(2)])
            if all(yes):
                assert np.allclose(b[2:], evaluate(p, L, E, FLIP)[1])
                assert abs(future(0, p, 200000, M, E, FLIP, False, 1234) - test[0]) < 1e-7
            assert max(abs(b[2:]-test)) < .025
    print("Verified branch equations at 15150 parameter pairs and 16 physical bid checks.")


if __name__ == "__main__":
    check()
