"""Reassemble the descriptive reanalysis of the locked first cohort."""
import csv
from pathlib import Path
import sys
import numpy as np
from panel import write, HERE


def read(path):
    with path.open(encoding='utf8') as f:
        return list(csv.DictReader(f))


def summarize(directory):
    raw = {row['case']:row for row in read(HERE/'tables'/'prices.csv') if row['stage']=='normal'}
    allrows = [r for p in sorted(directory.glob('prices[0-9]*.csv')) for r in read(p)]
    out=[]
    for name in sorted(set(z['case'] for z in allrows)):
        rows = [x for x in allrows if x['case']==name]
        assert sorted(int(x['key']) for x in rows)==list(range(20))
        avg = {k:np.mean([float(z[k]) for z in rows]) for k in rows[0] if k not in ('case','key')}
        for col in ['regular','retire','guarantee','strict','old','oldstrict']:
            assert abs(avg[col]-float(raw[name][col])) < 1e-6
        out.append(dict(case=name,**avg))
    assert len(out)==8
    write(HERE/'tables'/'recheck.csv',out)


if __name__=='__main__':
    summarize(Path(sys.argv[1]))
