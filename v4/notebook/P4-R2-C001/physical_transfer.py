"""Beam-local checks of translations between speed, momentum, work and recoil phase."""

import argparse
import hashlib
import tempfile
from itertools import combinations, product
from math import ceil, floor, pi, sqrt
from pathlib import Path
from urllib.request import urlopen

import numpy as np
from openpyxl import load_workbook


FILE = "41467_2024_50585_MOESM2_ESM.xlsx"
URL = "https://pmc-oa-opendata.s3.amazonaws.com/PMC11322301.1/" + FILE
DIGEST = "ae7827ad61f063fa92f2f0583df88d8e6ee48653b6109c9d4cbfed31a8b64dcf"


def get_source(folder):
    folder.mkdir(parents=True, exist_ok=True)
    path = folder / FILE
    if not path.exists():
        data = urlopen(URL, timeout=45).read()
        if hashlib.sha256(data).hexdigest() != DIGEST:
            raise ValueError("The downloaded source differs from the archived Figure 4 workbook.")
        path.write_bytes(data)
    if hashlib.sha256(path.read_bytes()).hexdigest() != DIGEST:
        raise ValueError("Figure 4 workbook failed its source checksum.")
    return path


def neutron():
    h = 6.62607015e-34
    mass, mass_u = 1.67492750056e-27, 0.00000000085e-27
    reduced, reduced_u = 2060.267004, 0.000084
    spacing, spacing_u = 192015.5702e-15, 0.0029e-15
    for name, lv, limits in (
        ("1998 wavelength x velocity",
         3.956033332e-7, (3.956033042e-7, 3.956033622e-7)),
        ("PTB-99 reduced x INRIM-09 spacing",
         reduced * spacing, ((reduced - reduced_u) * (spacing - spacing_u),
                             (reduced + reduced_u) * (spacing + spacing_u))),
    ):
        ratio = h / (mass * lv)
        lo, hi = h / ((mass + mass_u) * limits[1]), h / ((mass - mass_u) * limits[0])
        print(f"{name}: p/(mv)-1 = {(ratio-1)*1e9:.3f} ppb, one-unit box "
              f"[{(lo-1)*1e9:.3f},{(hi-1)*1e9:.3f}] ppb, Np/Nv-1 = {(ratio**2-1)*1e9:.3f} ppb")


def newton_from_optical(volts, rest_ev):
    # Invert the relativistic kinetic-energy coordinate used to publish the Doppler speed.
    x = volts / rest_ev
    return volts * (2 + x) / (2 * (1 + x)**2)


def beryllium():
    print("Be+, nominal 60 kV: speeds and speed-based Newton error relative to electrical work")
    for supply, delta_opt, u_opt, delta_cal, u_cal in (
        ("HT1", -12.0, 1.3 + 3.0, -15.24, 0.15 + 0.24),
        ("HT2", 39.0, 2.4 + 3.0, 38.45, 0.22 + 0.24),
    ):
        # Figure 4 uses original readout minus reference.
        optical = 60_000 - delta_opt
        rest = 9.0116 * 931.4941e6
        x = optical / rest
        beta = sqrt(x * (2 + x)) / (1 + x)
        for kind, electrical, box in (("original", 60_000, 0.0),
                                      ("electrical K1 extrapolation", 60_000 - delta_cal, u_cal)):
            center = newton_from_optical(optical, rest) / electrical
            ends = [newton_from_optical(o, r * 931.4941e6) / e
                    for o, r, e in product(
                        (optical - 2*u_opt, optical + 2*u_opt), (9.00, 9.02),
                        (electrical - 2*box, electrical + 2*box))]
            print(f"{supply} {kind}: v/c={beta:.7f}, bias {(center-1)*1e6:.2f} ppm, "
                  f"conditional box [{(min(ends)-1)*1e6:.2f},{(max(ends)-1)*1e6:.2f}] ppm")
    reference = 3.084905
    residuals = (3.152 - reference, 3.076 - reference)
    print(f"Mg 24/26 absolute discrepancy before/after (MHz): "
          f"{abs(residuals[0])*1000:.3f}/{abs(residuals[1])*1000:.3f}")


def linear_fit(t, phase, error):
    X = np.stack((np.ones_like(t), t), axis=1) / error[:, None]
    y = phase / error
    coef = np.linalg.lstsq(X, y, rcond=None)[0]
    return coef, np.linalg.inv(X.T @ X)


def box_slopes(t, phase, widths, interval):
    lo, hi = interval
    for i, j in combinations(range(len(t)), 2):
        dt = t[j] - t[i]
        diff = phase[j] - phase[i]
        total_width = widths[i] + widths[j]
        lo, hi = max(lo, (diff-total_width)/dt), min(hi, (diff+total_width)/dt)
    return (lo, hi) if lo <= hi else None


def merged(ranges):
    out = []
    for lo, hi in sorted(ranges):
        if out and lo <= out[-1][1] + 1e-11:
            out[-1] = (out[-1][0], max(hi, out[-1][1]))
        else:
            out.append((lo, hi))
    return out


def wrapped_candidates(t, y, error, cap_khz):
    phase = np.mod(y, 2*pi)
    interval = (0, cap_khz * 2*pi)
    shifts = [[0]]
    for i in range(1, len(t)):
        dt = t[i] - t[0]
        diff = phase[i] - phase[0]
        width = error[i] + error[0]
        lo = ceil((interval[0]*dt - diff - width)/(2*pi))
        hi = floor((interval[1]*dt - diff + width)/(2*pi))
        shifts.append(range(lo, hi+1))
    answer = []
    for cycles in product(*shifts):
        found = box_slopes(t, phase + 2*pi*np.array(cycles), error, interval)
        if found is not None:
            answer.append((cycles, found))
    return answer


def energy_ranges(plus, minus):
    return merged([((a+c)/(16*pi), (b+d)/(16*pi))
                   for (a, b), (c, d) in product(plus, minus)])


def retained_turns(phase, data, tolerance):
    true_counts = [np.floor(y/(2*pi)).astype(int) for y in phase]
    actual = [tuple(counts - counts[0]) for counts in true_counts]
    target = (3.72/(1+tolerance), 3.72/(1-tolerance))
    cases = [(a, b, (lo1+lo2)/(16*pi), (hi1+hi2)/(16*pi))
             for (a,(lo1,hi1)), (b,(lo2,hi2)) in product(*data)]

    def read(case, fn):
        return fn(case[0], case[1])

    def inspect(fn):
        preserve = fn(*actual)
        kept = [case for case in cases if read(case, fn) == preserve]
        lo, hi = min(row[2] for row in kept), max(row[3] for row in kept)
        return lo, hi, len(kept), target[0] <= lo and hi <= target[1]

    print(f"    feasible cycle assignments {len(data[0])}/{len(data[1])}; actual endpoint turns {actual[0][-1]}/{actual[1][-1]}")
    for name, query in (("first direction endpoint", lambda a,b:a[-1]),
                        ("both endpoints", lambda a,b:(a[-1],b[-1])),
                        ("sum of endpoints", lambda a,b:a[-1]+b[-1])):
        lo, hi, count, verdict = inspect(query)
        print(f"    {name}: {count} paired assignments, extrema [{lo:.5f},{hi:.5f}] kHz, 5% licensed {verdict}")
    for bits in range(1, 9):
        if inspect(lambda a,b:(a[-1]+b[-1]) % (2**bits))[-1]:
            print(f"    first power-of-two endpoint-sum residue that licenses 5%: {bits} bits")
            break
    values = {read(case, lambda a,b:a[-1]+b[-1]) for case in cases}
    print(f"    attainable endpoint sums: {len(values)}; range {min(values)}..{max(values)}")

    def verdict(rows):
        if all(target[0] <= row[2] and row[3] <= target[1] for row in rows):
            return 'yes'
        if all(row[3] < target[0] or row[2] > target[1] for row in rows):
            return 'no'
        return 'open'

    buckets = {}
    for row in cases:
        buckets.setdefault(row[0][-1]+row[1][-1], []).append(row)
    equal = 0
    for rows in buckets.values():
        with_sum = verdict(rows)
        equal += sum(verdict([case]) == with_sum for case in rows)
    print(f"    sum reproduces full 5% verdict for {equal}/{len(cases)} eligible paired assignments")


def recoil(path):
    wb = load_workbook(path, read_only=True, data_only=True)
    sheet = wb["Figure 4"]
    source = list(sheet.values)
    wb.close()
    data = np.array([row[:5] for row in source[4:] if isinstance(row[0], (int, float))])
    t, y1, e1, y2, e2 = data.T
    assert len(t) == 4 and np.allclose(t, (0.1, 0.3, 0.5, 0.75))
    slopes = []
    for label, err1, err2 in (("unweighted", np.ones(4), np.ones(4)), ("weighted", e1, e2)):
        (i1, s1), cov1 = linear_fit(t, y1, err1)
        (i2, s2), cov2 = linear_fit(t, y2, err2)
        f = (s1 + s2)/(16*pi)
        v_mm_s = (s1 - s2)*785e-9/(8*pi)*1e6
        conditional_se = sqrt(cov1[1, 1]+cov2[1, 1])/(16*pi)
        print(f"{label}: slopes {s1:.5f}, {s2:.5f} rad/ms, recoil {f:.6f} kHz, "
              f"v0 under quadratic dispersion {v_mm_s:.5f} mm/s")
        if label == "weighted":
            print(f"  nominal independent-Gaussian SE {conditional_se:.6f} kHz; intercepts {i1:.4f}, {i2:.4f} rad")
        slopes = [s1, s2]
    fit = np.array([row[5:8] for row in source[4:] if isinstance(row[5], (int, float))])
    t_fit, fit1, fit2 = fit.T
    s_given = [np.polyfit(t_fit, col, 1)[0] for col in (fit1, fit2)]
    print(f"Provided fit lines recoil {sum(s_given)/(16*pi):.6f} kHz; paper reports 3.77(6) kHz")
    for factor in (1, 2):
        plain = [box_slopes(t, y, factor*w, (0, 120*pi)) for y, w in ((y1,e1), (y2,e2))]
        assert all(v is not None for v in plain)
        direct = energy_ranges([plain[0]], [plain[1]])
        candidates = [wrapped_candidates(t, y, factor*w, 60) for y,w in ((y1,e1), (y2,e2))]
        wrapped = [merged([interval for _, interval in branch]) for branch in candidates]
        alternatives = energy_ranges(*wrapped)
        print(f"  {factor}x quoted error widths: unwrapped recoil kHz {direct[0][0]:.6f}..{direct[0][1]:.6f}; "
              f"wrapped bands per sign {len(wrapped[0])}/{len(wrapped[1])}, joint bands {len(alternatives)}, "
              f"extremes {alternatives[0][0]:.5f}..{alternatives[-1][1]:.5f}")
        for tolerance in (0.01, 0.05):
            target = (3.72/(1+tolerance), 3.72/(1-tolerance))
            contained = direct[0][0] >= target[0] and direct[0][1] <= target[1]
            assert any(b >= target[0] and a <= target[1] for a,b in alternatives)
            assert alternatives[0][0] < target[0] and alternatives[-1][1] > target[1]
            print(f"    unwrapped entire box within {tolerance:.0%} local task: {contained}")
        retained_turns((y1, y2), candidates, 0.05)
    # Exact branch ambiguity persists with perfect repeats at the original times.
    for slope in slopes:
        for alias in (-2, -1, 0, 1, 2):
            assert np.allclose(np.exp(1j*slope*t),
                               np.exp(1j*(slope+2*pi*20*alias)*t), atol=2e-12)
    for candidates in (2, 3, 4, 5, 8):
        sample = 0.1 + 0.05/candidates
        phases = sorted((20*alias*sample) % 1 for alias in range(candidates))
        gaps = np.diff(phases + [phases[0]+1])
        assert np.allclose(gaps, 1/candidates)
    print("For three otherwise identified aliases, a 0.1166667-ms scan separates their predictions by 2pi/3.")


if __name__ == "__main__":
    parser = argparse.ArgumentParser()
    parser.add_argument("--cache", type=Path, default=Path(tempfile.gettempdir()) / "vl_w2_recoil")
    args = parser.parse_args()
    neutron()
    beryllium()
    recoil(get_source(args.cache))
