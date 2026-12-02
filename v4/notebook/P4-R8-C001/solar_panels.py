"""Rejudge archived panel forecasts in original, recalibrated and radio units."""

import argparse
import hashlib
from pathlib import Path
from tempfile import gettempdir
from urllib.request import Request, urlopen

import numpy as np


DIRECTORY = Path(gettempdir()) / "value_logic_w8_c001" / "solar"
URLS = {"old": "https://www.sidc.be/SILSO/DATA/ARCHIVE/V1.0/monthssn.dat",
        "new": "https://www.sidc.be/SILSO/DATA/SN_ms_tot_V2.0.txt",
        "radio": "https://psl.noaa.gov/data/correlation/solar.data"}


DIGESTS = {
    "v1": "8ae3cf589a545988f76d1352993d70b88a43ad8403f9e6d43f14efe6a133dd3b",
    "v2": "363b445f501e4933f7bed3766f201ac0251bbc88970d957714a1f2ba85851196",
    "radio_raw": "e0f17bcf740fbb1b1357f05c8cd1773600005e9d241e29dd9cc311b17f75ef11",
}


def month(year, mm):
    return 12 * year + mm - 1


def date(i):
    return f"{i // 12:04}-{i % 12 + 1:02}"


START = tuple(month(*ym) for ym in ((1986,9), (1996,8), (2008,12), (2019,12)))


def series(directory):
    old, new, flux = {}, {}, {}
    for line in (directory / "old").read_text().splitlines():
        if line[27:32].strip():
            old[month(int(line[:4]), int(line[4:6]))] = float(line[27:32])
    for line in (directory / "new").read_text().splitlines():
        y, m, _, s = line.split()[:4]
        if float(s) >= 0:
            new[month(int(y), int(m))] = float(s)
    for line in (directory / "radio").read_text().splitlines():
        cols = line.split()
        if len(cols) == 13 and cols[0].isdigit():
            for m, raw in enumerate(cols[1:], 1):
                if float(raw) >= 0:
                    flux[month(int(cols[0]), m)] = float(raw) / 10
    weights = np.array([.5] + [1] * 11 + [.5]) / 12
    smooth = {t: float(np.dot(weights, [flux[i] for i in range(t-6,t+7)]))
              for t in flux if all(i in flux for i in range(t-6,t+7))}
    # Digest the actual interval consumed, unaffected by new solar cycles.
    for name, data in (("v1", old), ("v2", new), ("radio_raw", flux)):
        subset = sorted((i, x) for i, x in data.items() if month(1980,1) <= i < month(2020,7))
        serial = "".join(f"{date(i)} {x:.1f}\n" for i, x in subset)
        digest = hashlib.sha256(serial.encode("ascii")).hexdigest()
        if digest != DIGESTS[name]:
            raise ValueError(f"Historical {name} data changed. Expected {DIGESTS[name]}, got {digest}.")
        print(name, "historical data digest", digest)
    return old, new, smooth


def monotone_error(old, new, months):
    x = np.array([old[t] for t in months])
    y = np.array([new[t] for t in months])
    inversion = np.where(x[:, None] <= x[None, :], y[:, None] - y[None, :], -np.inf)
    i, j = np.unravel_index(np.argmax(inversion), inversion.shape)
    delta = inversion[i, j] / 2
    g = np.max(np.where(x[:, None] <= x[None, :], y[:, None] - delta, -np.inf), axis=0)
    assert np.max(np.abs(g-y)) <= delta + 1e-9
    return (float(delta), date(months[i]), date(months[j]))


def peak(data, begin, end):
    keys = sorted(t for t in data if begin <= t < end)
    t = max(keys, key=data.__getitem__)
    return t, data[t]


def study(old, new, radio):
    for i, (begin, end) in enumerate(zip(START, START[1:])):
        peaks = [peak(data, begin, end) for data in (old, new, radio)]
        print("cycle", 22 + i, "peaks (old, revised, radio)",
              [(date(t), round(x, 3)) for t, x in peaks])
        train = list(range(month(1981,1), begin-6))
        check = sorted(t for t in old if begin <= t < end and t in new and t in radio)
        slopes = []
        for name, target in (("revised", new), ("radio", radio)):
            x = np.array([old[t] for t in train])
            y = np.array([target[t] for t in train])
            slope, c = np.polyfit(x, y, 1)
            slopes.append((slope, c))
            obs = np.array([target[t] for t in check])
            xs = np.array([old[t] for t in check])
            difference = slope * xs + c - obs
            print(name, "train/check", len(train), len(check), "slope/intercept", round(slope, 5),
                  round(c, 5), "test MAE", round(float(np.abs(difference).mean()), 4),
                  "best monotone sup-error and witness", monotone_error(old, target, check))
            if name == "revised":
                print("raw counts as revised, MAE", round(float(np.mean(np.abs(xs - obs))), 4))
        forecasts = ((201,), (160,), (90,140))[i]
        for f in forecasts:
            estimates = [f] + [m * f + b for m, b in slopes]
            print("old forecast", f, "predicted maxima in three units",
                  [round(float(v), 3) for v in estimates], "absolute errors",
                  [round(float(abs(a - v)), 3) for a, (_, v) in zip(estimates, peaks)])
        if i == 0:
            print("cycle-22 actual radio forecast, observed minus 235", round(peaks[2][1] - 235, 3))
        if i == 1:
            t = month(2000,3)
            print("date errors of 1997 panel call (months)", [abs(t-v[0]) for v in peaks])
        if i == 2:
            for d in (month(2011,10), month(2012,8), month(2013,5)):
                print("cycle-24 date", date(d), "errors (months)", [abs(d-v[0]) for v in peaks])


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--data", type=Path, default=DIRECTORY)
    parser.add_argument("--fetch", action="store_true")
    args = parser.parse_args()
    if args.fetch:
        args.data.mkdir(parents=True, exist_ok=True)
        for name, url in URLS.items():
            if not (args.data / name).is_file():
                request = Request(url, headers={"User-Agent": "value-logic research replication"})
                with urlopen(request, timeout=30) as response:
                    (args.data / name).write_bytes(response.read())
    if not all((args.data / n).is_file() for n in URLS):
        parser.error("Pass --fetch or give the directory containing old, new and radio.")
    study(*series(args.data))


if __name__ == "__main__":
    main()
