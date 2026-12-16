"""Secondary finite-sample intervals for selected binary pair events.
P7-C003 · Codex (GPT-6)."""
from pathlib import Path
import csv
import sys
from scipy.stats import beta
from measure import table


def run(work):
    panels=['report','bundle','retire','career','dialect','margin','rival','port']
    picks=[['shared'],['pair'],['pay'],['long'],['acquire','all'],[],['two','pool'],
           ['balanced','uneven','reverse']]
    rows=[]
    for name,labels in zip(panels,picks):
        with (work/'tables'/f'{name}_tests.csv').open() as stream:
            tasks=list(csv.DictReader(stream))
        prob=.025/len(tasks)
        for task in tasks:
            if task['test'] not in labels:
                continue
            n=int(task['n'])
            p=float(task['mean'])
            k=round(n*p)
            assert abs(n*p-k)<1.e-6
            a=beta.ppf(prob,k,n-k+1) if k else 0.
            b=beta.ppf(1-prob,k+1,n-k) if k<n else 1.
            rows.append(dict(panel=name,test=task['test'],successes=k,n=n,
                 family=len(tasks),lower=a,upper=b))
    table(work,'pair_bands',rows)


if __name__=='__main__':
    run(Path(sys.argv[1]))
