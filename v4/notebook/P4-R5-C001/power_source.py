"""Pinned-period spot price observations, Bundesnetzagentur / SMARD via Energy-Charts."""

from datetime import datetime, timezone
import hashlib
import json
from pathlib import Path
import time

import numpy as np
import requests


HOURS = (6, 12, 18)
RECORDED_TICKS = "7af2b053d8b5e4ccfaffdc680de9b5c9f24fb246d1e13cb05620194b6b9260cd"


def observed(cache):
    cache.mkdir(parents=True, exist_ok=True)
    days = {}
    sources = {}
    for year in range(2020, 2025):
        start = int(datetime(year,1,1,tzinfo=timezone.utc).timestamp())
        end = int(datetime(year+1,1,1,tzinfo=timezone.utc).timestamp())-1
        url = f"https://api.energy-charts.info/price?bzn=DE-LU&start={start}&end={end}"
        path = cache/f"power-de-lu-{year}.json"
        if not path.exists():
            for retry in range(4):
                result = requests.get(url,timeout=55)
                if result.status_code != 429:
                    result.raise_for_status()
                    break
                time.sleep(min(30, int(result.headers.get("Retry-After", "10"))))
            result.raise_for_status()
            path.write_bytes(result.content)
        raw = path.read_bytes()
        block = json.loads(raw)
        assert "CC BY 4.0" in block["license_info"] and len(block["price"])==len(block["unix_seconds"])
        sources[year] = dict(url=url,sha256=hashlib.sha256(raw).hexdigest(),license=block["license_info"])
        for stamp, value in zip(block["unix_seconds"],block["price"]):
            if value is None:
                continue
            t = datetime.fromtimestamp(stamp,timezone.utc)
            if t.year==year and t.hour in HOURS and t.minute==0:
                days.setdefault(t.date(), {})[t.hour]=float(value)
    calendar = sorted(d for d,s in days.items() if len(s)==len(HOURS))
    cash = np.array([[days[d][hour] for hour in HOURS] for d in calendar])
    ticks = np.rint((np.clip(cash,-50,250)+50)/25).astype(int)
    canonical = "\n".join(f"{d} "+",".join(str(x) for x in row) for d,row in zip(calendar,ticks))
    digest = hashlib.sha256(canonical.encode()).hexdigest()
    if digest != RECORDED_TICKS:
        raise ValueError(f"Historical date/settlement series changed: expected {RECORDED_TICKS}, got {digest}")
    return calendar,ticks,dict(raw=sources,derived_sha256=digest,complete_days=len(calendar),
                               hours_utc=list(HOURS),outside_contract_range=int(((cash< -50)|(cash>250)).sum()))


if __name__=="__main__":
    import argparse
    parser=argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--cache",type=Path,required=True)
    args=parser.parse_args()
    print(json.dumps(observed(args.cache)[2],indent=2))
