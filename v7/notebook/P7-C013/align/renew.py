"""P7-C013. Fixed tests for the second panel. Codex (GPT-6)."""
from trial import dump
from option import sample, np
from scipy.stats import t
from pathlib import Path
import argparse

BASE, NUM = 52061913, 128
TESTS = [
    ('joint128',1,.97),
    ('policy',1,.14),
    ('concord128',-1,.62),
    ('some_use',-1,.12),
    ('many_use',-1,.06),
    ('many_option',1,60.),
    ('uptake',1,.16),
    ('rarity',1,.16),
    ('repair',1,.16),
    ('model',1,.95),
    ('cover',1,.80),
    ('many_report_net',1,58.),
    ('many_cash_net',1,58.),
    ('rich_report_keep',-1,.01),
    ('shift_use',-1,.01),
    ('twins_right_count',1,.985),
    ('recover',1,600.),
    ('turn',1,.98),
    ('copies_audit_net',1,475.),
]


def main(dest):
    blocks = [dict(i=i,**sample(BASE+i)) for i in range(NUM)]
    dump(dest/'history.csv',blocks)
    rows = []
    z = t.ppf(1-.025/len(TESTS),NUM-1)
    for name,direction,minimum in TESTS:
        vals = np.array([x[name] for x in blocks])
        mean = vals.mean()
        half = z*vals.std(ddof=1)/np.sqrt(NUM)
        rows.append(dict(name=name,side='>' if direction>0 else '<',bound=minimum,
                         mean=mean,lower=mean-half,upper=mean+half,
                         passed=int(direction*(mean-minimum)>half)))
    dump(dest/'margins.csv',rows)
    print(sum(r['passed'] for r in rows),'of',len(rows))


if __name__=='__main__':
    parser = argparse.ArgumentParser()
    parser.add_argument('dest',type=Path,nargs='?',default=Path(__file__).parent)
    main(parser.parse_args().dest)
