"""P7-C013. Fixed prospective margins for the alignment buyers. Codex (GPT-6)."""
import argparse
import csv
from pathlib import Path
from scipy.stats import t
from buyers import block, np

SEED, BLOCKS = 91325103,64
# A + sign specifies a lower bound. A - sign specifies an upper bound.
TESTS = [
    ('value', 1, .025),
    ('gap_name', 1, .006),
    ('gap_sample', 1, .004),
    ('H_ask', -1, .00005),
    ('H_extra', -1, .0013),
    ('I_anon', -1, .0011),
    ('U_anon', -1, .0011),
    ('H4_active', 1, .89),
    ('shift', 1, .87),
    ('flexibility', 1, .003),
    ('free_sample', 1, .60),
    ('decline_many', 1, .94),
    ('decline_extra', 1, .91),
    ('cheap', 1, .35),
    ('dear', 1, .22),
]


def dump(path,rows):
    with path.open('w',encoding='utf-8',newline='') as file:
        output = csv.DictWriter(file,fieldnames=list(rows[0]),lineterminator='\n')
        output.writeheader()
        output.writerows(rows)


def main(dest):
    records = [dict(i=i,**block(SEED+i)) for i in range(BLOCKS)]
    cut = t.ppf(1-.05/(2*len(TESTS)),BLOCKS-1)
    rows = []
    for name, sign, bound in TESTS:
        x = np.array([row[name] for row in records])
        mean = x.mean()
        margin = cut*x.std(ddof=1)/np.sqrt(BLOCKS)
        rows.append(dict(name=name,want='>' if sign>0 else '<',bound=bound,
                         mean=mean,lower=mean-margin,upper=mean+margin,
                         cleared=int((mean-bound)*sign > margin)))
    dump(dest/'blocks.csv',records)
    dump(dest/'tests.csv',rows)
    print(sum(row['cleared'] for row in rows),'of',len(TESTS))


if __name__ == '__main__':
    parser = argparse.ArgumentParser()
    parser.add_argument('dest',nargs='?',type=Path,default=Path(__file__).parent)
    main(parser.parse_args().dest)
