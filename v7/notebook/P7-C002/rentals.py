"""Two time-ordered UCI rental records. See data.md for sources and scope."""
import hashlib
from pathlib import Path
from zipfile import ZipFile
import urllib.request
import io
import sys
import numpy as np
import pandas as pd

DC = "https://archive.ics.uci.edu/static/public/275/bike+sharing+dataset.zip"
HOUR = "e03de4ee4ef4dc376ac6e04bf829673c6269e8eba5c60fa121640fa2f829504f"


def digest(x):
    return hashlib.sha256(x).hexdigest()


def hourfile(tmp):
    path = tmp/"dc.zip"
    if not path.exists():
        with urllib.request.urlopen(DC,timeout=90) as r:
            blob = r.read()
        with ZipFile(io.BytesIO(blob)) as z:
            assert digest(z.read("hour.csv")) == HOUR
        path.write_bytes(blob)
    with ZipFile(path) as z:
        raw = z.read("hour.csv")
    assert digest(raw) == HOUR
    h = pd.read_csv(io.BytesIO(raw),parse_dates=["dteday"])
    return pd.DataFrame(dict(day=h.dteday, hour=h.hr, rentals=h.cnt, open=1,
        holiday=h.holiday, temperature=h.temp, humidity=h.hum, wind=h.windspeed))


SEOUL = "https://archive.ics.uci.edu/static/public/560/seoul+bike+sharing+demand.zip"
KOREA = "373339b71a8935d69e9af0abf26a70744632119862eeb3919efb389a7b749c60"


def seoul(tmp):
    path = tmp/"seoul.zip"
    if not path.exists():
        with urllib.request.urlopen(SEOUL,timeout=90) as r:
            blob = r.read()
        with ZipFile(io.BytesIO(blob)) as z:
            assert digest(z.read("SeoulBikeData.csv")) == KOREA
        path.write_bytes(blob)
    with ZipFile(path) as z:
        raw = z.read("SeoulBikeData.csv")
    assert digest(raw)==KOREA
    h = pd.read_csv(io.BytesIO(raw),encoding="latin-1")
    assert set(h["Functioning Day"])=={"Yes","No"}
    assert set(h.Holiday)=={"No Holiday","Holiday"}
    day = pd.to_datetime(h.Date,format="%d/%m/%Y")
    return pd.DataFrame(dict(day=day, hour=h.Hour, rentals=h["Rented Bike Count"],
        open=(h["Functioning Day"]=="Yes").astype(int),
        holiday=(h.Holiday=="Holiday").astype(int), temperature=h["Temperature(°C)"],
        humidity=h["Humidity(%)"], wind=h["Wind speed (m/s)"]))


def cities(tmp):
    return {tag:frame(daily(reader(tmp))) for tag,reader in
            (("dc",hourfile),("seoul",seoul))}


def daily(h):
    """A day is eligible if it has operating data for every hour 06-20."""
    h = h[h.hour.between(6,20) & (h.open==1)].copy()
    assert not h.duplicated(["day","hour"]).any()
    counts = h.pivot(index="day", columns="hour", values="rentals").dropna().sort_index()
    assert (counts>=0).all().all() and list(counts)==list(range(6,21))
    am = h.loc[h.hour<=9].groupby("day").mean().reindex(counts.index)
    # Today’s calendar, 06–09 weather and counts. Buyers decide once at 10.
    t = pd.DataFrame(index=counts.index)
    t["work"] = ((counts.index.dayofweek<5) & (am.holiday==0)).astype(int)
    t["holiday"] = am.holiday
    t["week"] = counts.index.dayofweek
    for k in ("temperature","humidity","wind"):
        t[k] = am[k]
    for name,lo,hi in (("am",6,9),("mid",10,15),("eve",16,20)):
        t[name] = counts.loc[:,lo:hi].sum(1)
    t["peak"] = counts.loc[:,16:20].max(1)
    t["whole"] = t.mid+t.eve
    t["late_am"] = counts.loc[:,9]
    t["early_am"] = counts.loc[:,6:7].sum(1)
    assert np.isfinite(t.to_numpy()).all()
    return t


def frame(days):
    """Normalize each day using only earlier observations of its day type."""
    days = days.copy()
    for name in ("am","mid","eve","peak","whole","late_am","early_am"):
        ref = pd.Series(index=days.index,dtype=float)
        for _,part in days.groupby("work"):
            ref.loc[part.index] = part[name].rolling("42D",closed="left",min_periods=4).median()
        days[name+"_rel"] = days[name]/(days[name]+ref).clip(lower=1.)
        days[name+"_typical"] = ref
    # Demand surprises relative to analogous working/nonworking days.
    days["high"] = days.mid_rel
    days["quiet"] = 1-days.peak_rel
    days["defer"] = 1-days.mid_rel
    days["spread"] = .5+.5*(days.eve_rel-days.mid_rel)
    days["joint"] = .5*(days.mid_rel+days.peak_rel)
    days["usual"] = 1.-2.*abs(days.whole_rel-.5)
    for name in ("mid_rel","eve_rel","peak_rel","whole_rel","am_rel","temperature","humidity"):
        days[name+"_lag"] = days[name].shift(1)
        days[name+"_week"] = days[name].rolling("7D",closed="left",min_periods=2).mean()
    for name in ("temperature","humidity","wind"):
        days[name+"_change"] = days[name]-days[name].rolling("21D",closed="left",min_periods=4).mean()
    days["annual_sin"] = np.sin(2*np.pi*days.index.dayofyear/365.25)
    days["annual_cos"] = np.cos(2*np.pi*days.index.dayofyear/365.25)
    days["dow_sin"] = np.sin(2*np.pi*days.week/7.)
    days["dow_cos"] = np.cos(2*np.pi*days.week/7.)
    return days.dropna()


PUBLIC = ("work","holiday","dow_sin","dow_cos","annual_sin","annual_cos",
          "mid_rel_lag","peak_rel_lag","mid_rel_week","peak_rel_week",
          "am_rel_week","whole_rel_week")
PRIVATE = ("am_rel","late_am_rel","early_am_rel",
           "temperature_change","humidity_change","wind_change")
TARGETS = ("high","quiet","defer","joint","spread","usual")


if __name__=="__main__":
    tmp=Path(sys.argv[1])
    hourly=hourfile(tmp)
    days=daily(hourly)
    f=frame(days)
    print(len(hourly),len(days),len(f),f.index.min(),f.index.max())
    print(f[list(TARGETS)].describe().round(3))
    print(f[list(TARGETS[:2])+list(PRIVATE)].corr().iloc[:,:2].round(3))
