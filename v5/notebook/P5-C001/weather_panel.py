"""Public forecast archive for P5-C001, Codex (GPT-6.3 Astra).
Usage: python weather_panel.py [local-zip]
The data are read in memory unless a local copy is supplied. No extraction.
"""
import hashlib
import io
from pathlib import Path
import sys
from urllib.request import urlopen
from zipfile import ZipFile

import numpy as np
import pandas as pd

URL = "https://ww2.amstat.org/sections/graphics/datasets/DataExpo2018.zip"
SHA256 = "a8770afcb9f5f41c6363a5092a3bbe9a1d003a92b61085bc0df5e7325f3797ea"
S = np.arange(-15.5, 16.)
START = pd.Timestamp("2014-09-01")
CUT = pd.Timestamp("2016-08-24")
TEST = pd.Timestamp("2016-09-01")
END = pd.Timestamp("2017-08-31")


def unique_rows(frame, keys, value):
    # Discard entire keys with conflicting values, including missing vs present.
    frame = frame[keys + [value]].drop_duplicates()
    frame = frame[~frame.duplicated(keys, keep=False)]
    return frame[frame[value].between(-100, 150)].copy()


def load(path=None):
    if path is None:
        with urlopen(URL, timeout=50) as src:
            data = src.read()
    else:
        data = Path(path).read_bytes()
    if hashlib.sha256(data).hexdigest() != SHA256:
        raise ValueError("Archive digest differs from the scored version")
    with ZipFile(io.BytesIO(data)) as z:
        sites = pd.read_csv(z.open("locations.csv"))
        sites["id"] = sites.index + 1
        obs = pd.read_csv(z.open("histWeather.csv"),
                          usecols=["Date", "Max_TemperatureF", "AirPtCd"])
        raw = pd.read_csv(z.open("forecast.dat"), sep=r"\s+", header=None, dtype={2: str},
                          names=["id", "Date", "F", "kind", "issued"])
    rows = raw[raw.kind == "MaxTemp"].copy()
    rows["Date"] = pd.to_datetime(rows.Date, format="%Y-%m-%d")
    rows["lead"] = (rows.Date - pd.to_datetime(rows.issued, format="%Y-%m-%d")).dt.days
    rows["F"] = pd.to_numeric(rows.F, errors="coerce")
    rows = unique_rows(rows[rows.lead.isin([1, 2, 4])], ["id", "Date", "lead"], "F")
    wide = rows.pivot(index=["id", "Date"], columns="lead", values="F")
    wide.columns = ["F" + str(x) for x in wide.columns]
    obs["Date"] = pd.to_datetime(obs.Date, format="%Y-%m-%d")
    obs = unique_rows(obs, ["Date", "AirPtCd"], "Max_TemperatureF")
    obs = obs.rename(columns={"Max_TemperatureF": "T"})
    panel = (wide.reset_index().merge(sites, on="id", validate="many_to_one")
             .merge(obs, on=["AirPtCd", "Date"], validate="many_to_one")
             .sort_values(["id", "Date"]))
    assert not panel.duplicated(["id", "Date"]).any()
    return panel


def groups(panel, lead):
    prior = "F" + str(lead)
    base = panel.dropna(subset=[prior, "F1", "T"]).copy()
    for col, original in (("X", "F1"), ("Y", "T")):
        base[col] = np.clip(np.rint(base[original] - base[prior]), -16, 16)
    rows = []
    for site, group in base.groupby("id"):
        early = group[group.Date.between(START, CUT)].copy()
        late = group[group.Date.between(TEST, END)].copy()
        if len(early) >= 300 and len(late) >= 180:
            rows.append((int(site), early, late))
    return rows


def scores(data):
    x = data.X.to_numpy()
    y = data.Y.to_numpy()
    active = (x[:, None] > S).astype(float)
    d = active - (0 > S)
    v = d * (y[:, None] - S)
    assert np.all(d * np.sign(S) == abs(d))
    assert np.allclose(d.sum(1), x)
    assert np.allclose((d * (x[:, None] - S)).sum(1), x ** 2 / 2)
    return x, y, d, v


def describe(panel, lead):
    rows = groups(panel, lead)
    print("lead, eligible", lead, len(rows))
    for j, days in ((1, (CUT - START).days + 1), (2, (END - TEST).days + 1)):
        counts = np.array([len(r[j]) for r in rows])
        print("days, dates seen, rows, possible, range", days,
              pd.concat([r[j].Date for r in rows]).nunique(),
              counts.sum(), 113 * days, counts.min(), counts.max())
        joint = pd.concat([r[j] for r in rows])
        x, y, d, v = scores(joint)
        forecast = joint["F" + str(lead)]
        print("capped X,Y", (abs(joint.F1 - forecast) > 16).sum(),
              (abs(joint["T"] - forecast) > 16).sum())
        print("bit probability, change area, avg benefit, average error",
              np.abs(d).mean(), np.abs(x).mean(), v.mean(), y.mean())


if __name__ == "__main__":
    raw = load(sys.argv[1] if len(sys.argv) > 1 else None)
    for horizon in (4, 2):
        describe(raw, horizon)
