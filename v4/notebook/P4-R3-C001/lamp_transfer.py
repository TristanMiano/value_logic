"""Change of illumination on measured SFU input/output spectra.

The target is luminance divided by the contemporaneous white-standard luminance.
No measured output from a held-out exposure is supplied to a predictor.
"""

from itertools import combinations

import numpy as np
from scipy.linalg import null_space

from spectral_data import cie_table, paired_lamps


def normalize(pairs, eye):
    lamps = pairs[:, 0, :]
    white = lamps @ eye
    assert np.all(white > 0)
    return lamps / white[:, None], pairs[:, 1, :] / white[:, None]


def prediction(lamps, emissions, target_lamp, eye):
    # The freely fitted per-wavelength response may exceed one. A high
    # apparent radiance factor is possible with fluorescence.
    denominator = (lamps**2).sum(axis=0)
    response = np.divide((lamps * emissions).sum(axis=0), denominator,
                         out=np.zeros_like(denominator), where=denominator > 0)
    diagonal = target_lamp * response

    # Fit coefficients from measured WHITE-reference spectra alone. An affine
    # sum ensures exact transfer of a constant normalized response. The new
    # lamp can require extrapolation outside the physical convex hull.
    base = np.full(len(lamps), 1 / len(lamps))
    frame = null_space(np.ones((1, len(lamps))))
    correction = np.linalg.lstsq((lamps.T @ frame), target_lamp - base @ lamps,
                                  rcond=1e-9)[0]
    weights = base + frame @ correction
    assert abs(weights.sum() - 1) < 1e-8
    transported = weights @ emissions
    nearest = emissions[np.argmin(np.linalg.norm(lamps - target_lamp, axis=1))]
    return (np.array([nearest @ eye, diagonal @ eye, transported @ eye]),
            np.linalg.norm(weights, 1),
            np.linalg.norm(weights @ lamps - target_lamp) / np.linalg.norm(target_lamp))


def leave_one_out(lamps, emissions, eye):
    rows = []
    for j, lamp in enumerate(lamps):
        take = np.arange(len(lamps)) != j
        values, norm, residual = prediction(lamps[take], emissions[take], lamp, eye)
        rows.append((values - emissions[j] @ eye, norm, residual))
    return rows


def choice_on_training(lamps, emissions, eye):
    # The two competing representations are the last two entries. Ties give
    # the reusable diagonal rule priority. Selection sees calibration data only.
    errors = np.array([r[0] for r in leave_one_out(lamps, emissions, eye)])
    return 1 + int(np.argmin(np.abs(errors[:, 1:]).mean(axis=0)))


def summarize(label, errors):
    a = np.abs(errors)
    stats = (a.mean(), np.median(a), a.max(), (a <= .005).sum(), (a <= .02).sum())
    print(f"{label:<16} {stats[0]:.6f} {stats[1]:.6f} {stats[2]:.6f} "
          f"{stats[3]:3d}/{len(a)} {stats[4]:3d}/{len(a)}")


def main():
    eye = cie_table("CIE_xyz_1931_2deg.csv", np.arange(380, 781, 4))[:, 1]
    all_errors = []
    older_to_first, first_to_older = [], []
    norms, residuals = [], []
    distances = []
    for index, groups in enumerate(paired_lamps(), 1):
        lamps, emissions = normalize(groups[0], eye)
        rows = leave_one_out(lamps, emissions, eye)
        errors = np.array([r[0] for r in rows])
        norms.extend(r[1] for r in rows)
        residuals.extend(r[2] for r in rows)
        chosen = []
        for j in range(len(lamps)):
            take = np.arange(len(lamps)) != j
            method = choice_on_training(lamps[take], emissions[take], eye)
            chosen.append(errors[j, method])
        all_errors.extend(np.column_stack([errors, chosen]))
        means = np.abs(errors[:, 1:]).mean(axis=0)
        print(f"surface {index:2d}: mean absolute error diagonal {means[0]:.5f}, "
              f"lamp transfer {means[1]:.5f}")
        unit = lamps / np.linalg.norm(lamps, axis=1)[:, None]
        distances.extend(np.linalg.norm(a - b) for a, b in combinations(unit, 2))
        if len(groups) == 2:
            old_x, old_y = normalize(groups[1], eye)
            for train_x, train_y, test_x, test_y, output in (
                (old_x, old_y, lamps, emissions, older_to_first),
                (lamps, emissions, old_x, old_y, first_to_older),
            ):
                for x, y in zip(test_x, test_y):
                    values, _, _ = prediction(train_x, train_y, x, eye)
                    output.append(values - y @ eye)
    print("method           mean-abs median-abs maximum  within .005/.02 white units")
    for j, name in enumerate(("nearest lamp", "diagonal", "lamp transfer", "training choice")):
        summarize(name, np.array(all_errors)[:, j])
    print("Transfer-weight 1-norm median/max:", *(f"{v:.3f}" for v in (np.median(norms), max(norms))))
    print("Relative lamp fit residual median/max:", *(f"{v:.4f}" for v in (np.median(residuals), max(residuals))))
    print("Closest/furthest pair of distinct normalized directions:", f"{min(distances):.4f}/{max(distances):.4f}")
    for label, block in (("older to first", older_to_first), ("first to older", first_to_older)):
        print(label)
        for j, name in enumerate(("nearest lamp", "diagonal", "lamp transfer")):
            summarize(name, np.array(block)[:, j])


if __name__ == "__main__":
    main()
