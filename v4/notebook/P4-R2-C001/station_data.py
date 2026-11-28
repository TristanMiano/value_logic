"""Retrieve or verify the fixed NOAA USCRN station panel used in W2."""

import argparse
from concurrent.futures import ThreadPoolExecutor
from hashlib import sha256
from pathlib import Path
import re
from urllib.request import urlopen

BASE = "https://www.ncei.noaa.gov/pub/data/uscrn/products/daily01"
YEARS = range(2017, 2023)
STATES = set("AL AZ AR CA CO CT DE FL GA ID IL IN IA KS KY LA ME MD MA MI MN MS MO MT NE NV NH NJ NM NY NC ND OH OK OR PA RI SC SD TN TX UT VT VA WA WV WI WY".split())
MANIFEST = Path(__file__).with_name("station_panel.txt")


def station_sample():
    common = None
    for year in YEARS:
        with urlopen(f"{BASE}/{year}/", timeout=45) as response:
            index = response.read().decode()
        names = set(re.findall(fr'href="CRND0103-{year}-([A-Za-z0-9_.-]+)\.txt"', index))
        if not names:
            raise ValueError(f"No stations listed for {year}")
        common = names if common is None else common & names
    return [min(sites) for state in sorted(STATES)
            if (sites := [s for s in common if s.startswith(state + "_")])]


def digest_station(directory, station):
    digest = sha256()
    for year in YEARS:
        name = f"CRND0103-{year}-{station}.txt"
        target = directory / name
        if not target.exists():
            with urlopen(f"{BASE}/{year}/{name}", timeout=60) as response:
                data = response.read()
            if not data.split(maxsplit=1)[0].isdigit():
                raise ValueError(f"Unexpected data in {name}")
            target.write_bytes(data)
        data = target.read_bytes()
        digest.update(len(data).to_bytes(8, "big"))
        digest.update(data)
    return station, digest.hexdigest()


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("directory", type=Path)
    parser.add_argument("--select", action="store_true",
                        help="select by six annual directories and print a new manifest")
    args = parser.parse_args()
    args.directory.mkdir(parents=True, exist_ok=True)
    expected = {} if args.select else dict(line.split() for line in MANIFEST.read_text().splitlines())
    stations = station_sample() if args.select else list(expected)
    with ThreadPoolExecutor(max_workers=4) as pool:
        records = list(pool.map(lambda s: digest_station(args.directory, s), stations))
    if args.select:
        for station, digest in records:
            print(station, digest)
    else:
        if dict(records) != expected:
            changed = [station for station, digest in records if digest != expected[station]]
            raise ValueError(f"Panel bytes differ at {changed}")
        print(f"Verified {len(stations)} stations, {len(stations) * len(YEARS)} annual files.")


if __name__ == "__main__":
    main()
