"""One file per replicate, then office_summary.py."""
from office_test import *
import argparse
from pathlib import Path
import csv,time

START,END=230401,230441
ARMS=['price','plain','same','many','direct']


def output(path,rows):
    keys=sorted(set().union(*(set(r) for r in rows))-{'seed','arm'})
    tmp=path.with_suffix('.tmp')
    with tmp.open('w',encoding='utf-8',newline='') as f:
        writer=csv.DictWriter(f,['seed','arm']+keys,lineterminator='\n')
        writer.writeheader()
        for row in rows:
            writer.writerow({k:(v if k in ('seed','arm') else '%.10g'%v) for k,v in row.items()})
    tmp.replace(path)


def run(folder,seed,steps,verbose):
    file=folder/f'office{seed}.csv'
    if file.is_file():
        return
    t=time.monotonic()
    rows=[]
    for kind in ARMS:
        net=train(kind,seed,steps)
        m=evaluate_model(net,seed)
        rows.append(dict(seed=seed,arm=kind,**m))
        if verbose:
            print(kind,*(str(k)+'='+str(round(m[k],5)) for k in
                  ('profit','acq','use','oracle','priceerr','worst','total','truth_XOR','depth3','depend_fix','swap','control','natural','external','swap_err') if k in m))
    output(file,rows)
    print('finished',seed,round(time.monotonic()-t,1),flush=True)


if __name__=='__main__':
    p=argparse.ArgumentParser()
    p.add_argument('folder',type=Path)
    p.add_argument('--start',type=int,default=START)
    p.add_argument('--end',type=int,default=END)
    p.add_argument('--steps',type=int,default=3800)
    p.add_argument('--verbose',action='store_true')
    args=p.parse_args()
    args.folder.mkdir(exist_ok=True,parents=True)
    for seed in range(args.start,args.end):
        run(args.folder,seed,args.steps,args.verbose)
