"""Numerical checks on the constant-scale example in T244."""
from itertools import permutations
import numpy as np


def characters(d):
    return np.array([[(-1)**((i & j).bit_count()) for j in range(1, d)]
                     for i in range(d)])


def masks(d):
    c = characters(d)
    assert np.array_equal(c@c.T, d*np.eye(d)-1)
    for m in range(1, d+1):
        # For each name compare the predicted answers under all offsets.
        prediction = (c[np.arange(d)[:, None] ^ np.arange(m)[None, :]]+1)/2
        measured = prediction.var(axis=1).mean()
        assert np.isclose(measured, (1-1/m)*d/(4*(d-1)))


def label_pool(d):
    mats = np.eye(d)[np.array(list(permutations(range(d))))]-1/d
    data = mats.reshape(len(mats), -1)
    spectrum = np.linalg.eigvalsh(data.T@data/len(mats))
    assert np.count_nonzero(spectrum > 1.e-9) == (d-1)**2
    assert np.allclose(spectrum[spectrum > 1.e-9], 1/(d-1))
    for m in range(1, d+1):
        msg = mats[:, 0, :].argmax(1) % m
        conditional = np.stack([mats[msg == j].mean(0) for j in range(m)])
        available = np.mean(np.sum(conditional[msg]**2, axis=(1, 2)))
        assert np.isclose(available, (m-1)/(d-1))
        if d in (2, 4):
            answers = (conditional[msg]@characters(d))/2
            assert np.isclose((answers**2).mean(), (m-1)/(4*(d-1)**2))


if __name__ == "__main__":
    for d in range(2, 8):
        label_pool(d)
    for d in (2, 4, 8, 16, 32, 64):
        masks(d)
    print("mask and permutation checks passed")
