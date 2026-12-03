"""Access the public BIPM monthly archive. Downloads are cached outside the repository."""

import argparse
from concurrent.futures import ThreadPoolExecutor
from datetime import date
from pathlib import Path
from tempfile import gettempdir
from urllib.request import Request, urlopen
import re

import numpy as np


ROOT = 'https://webtai.bipm.org/ftp/pub/tai/other-products/'
CACHE = Path(gettempdir()) / 'vl-w8-bipm'
STANDARDS = """it_csf2 it_yb1 kriss_yb1 lneop_fo1 lneop_fo2 lneop_fom lneop_forb
lneop_sr2 lneop_srb metas_foc2 mikes_sr+1 nict_sr1 nim5 nim6 nim_sr1 nist_f1
nist_f2 nist_f4 nist_yb1 nmij_f2 nmij_yb1 npl_csf2 npl_e3yb+3 npl_sr1 npli_csf1
nrc_fcs2 nrc_sr+1 nrc_srioc1 ntsc_csf2 ntsc_sr2 ptb_cs1 ptb_cs2 ptb_csf1
ptb_csf2 ptb_yb1e3 su_csfo2""".split()
ORIGINS = range(2018*12+11, 2024*12+9, 3)


def name(series, month):
    year, zero_month = divmod(month, 12)
    prefix = 'w' if series == 'weights' else 'r'
    return f'{series}/{prefix}{year%100:02d}.{zero_month+1:02d}'


def sources():
    monthly = {file for t in ORIGINS for file in
               (name('rates', t), name('weights', t), name('rates', t+2))}
    return sorted(monthly | {'ealtai/feal-ftai', 'taipsfs/fpsfs-ftai'}
                  | {f'taipsfs/{s}-ftai' for s in STANDARDS})


def path(file):
    return CACHE / file.replace('/', '_')


def download(file):
    destination = path(file)
    if destination.exists():
        return
    req = Request(ROOT + file, headers={'User-Agent':'value-logic research, public archive'})
    with urlopen(req, timeout=35) as response:
        data = response.read()
    if len(data) < 60 or b'<html>' in data[:200].lower():
        raise ValueError(file)
    destination.write_bytes(data)


def text(file):
    return path(file).read_text(encoding='latin1').splitlines()


def clock_file(file):
    rows = {}
    header = None
    for line in text(file):
        bits = line.split()
        if not bits:
            continue
        if bits[0] == 'LAB.' and bits[1] == 'CLOCK':
            header = [int(s) for s in bits[2:] if s.isdigit()]
            continue
        if not header or len(bits) < 3+len(header) or not all(s.isdigit() for s in bits[1:3]):
            continue
        lab, model, serial = bits[:3]
        key = lab, int(model), int(serial)
        if key in rows:
            raise ValueError(f'duplicate {file} {key}')
        rows[key] = np.array([np.nan if '*' in x else float(x) for x in bits[3:3+len(header)]])
    if not header or len(header) != 6 or len(rows) < 300:
        raise ValueError(f'unexpected BIPM clock format in {file}')
    return np.array(header), rows


def mjd(year, month, day):
    return (date(year,month,day) - date(1858,11,17)).days


def calibrations():
    out = []
    pattern = re.compile(r'^\s*\d{4}\s+\w{3}\s+\d+\s+-\s+\d{4}\s+\w{3}\s+\d+\s+(\d{5})\s+(\d{5})\s+([-\d.]+)')
    for line in text('ealtai/feal-ftai'):
        match = pattern.match(line)
        if match:
            lo,hi,scale = match.groups()
            out.append((int(lo),int(hi),100*float(scale)))  # now in 1e-15
    return out


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument('--fetch', action='store_true')
    args = parser.parse_args()
    files = sources()
    if args.fetch:
        CACHE.mkdir(parents=True,exist_ok=True)
        with ThreadPoolExecutor(max_workers=4) as pool:
            list(pool.map(download, files))
    missing = [file for file in files if not path(file).is_file()]
    if missing:
        raise SystemExit(f'{len(missing)} missing files; run with --fetch')
    print(len(files), 'BIPM files', sum(path(s).stat().st_size for s in files), 'bytes cached')


if __name__ == '__main__':
    main()
