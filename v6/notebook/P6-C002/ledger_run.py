"""One sample-matched evaluation for each independent training seed."""
from ledger_test import *
from office_run import output
from pathlib import Path
import argparse

START,END=621600,621640
STEPS,N=4800,384
ARMS=['one','many','back','replay','tilt','both','teach','linear','exact']


def run(seed,folder,steps=STEPS,n=N):
    file=folder/f'ledger{seed}.csv'
    if file.exists():
        return
    begin=time.monotonic()
    rows=[]
    for k in ARMS:
        if k=='one':
            m=train(seed,steps=steps,n=n)
        elif k=='many':
            m=train(seed,d=8,steps=steps,n=n)
        elif k=='back':
            pass  # Keep the SAME wide model for quote-based re-entry.
        elif k in ('replay','tilt','both'):
            m=train(seed,steps=steps,n=n,tilt=k!='replay',replay=k!='tilt')
        elif k=='teach':
            m=train(seed,truth=True,steps=steps,n=n)
        elif k=='linear':
            m=fit_linear(seed,steps,n)
        elif k=='exact':
            m=None
        d=probe(m,seed,reset=k=='back')
        rows.append(dict(arm=k,seed=seed,**d))
    output(file,rows)
    print('finished',seed,round(time.monotonic()-begin,1),flush=True)


if __name__=='__main__':
    p=argparse.ArgumentParser()
    p.add_argument('folder',type=Path)
    p.add_argument('--start',type=int,default=START)
    p.add_argument('--end',type=int,default=END)
    p.add_argument('--steps',type=int,default=STEPS)
    a=p.parse_args()
    a.folder.mkdir(exist_ok=True,parents=True)
    for seed in range(a.start,a.end):
        run(seed,a.folder,a.steps)
