"""Repeatable batches of matched fits, one file per independent seed."""
from memory_test import assess,learn
from office_run import output
from pathlib import Path
import time,argparse

START,END=420610,420658
METHODS=dict(keep=(2,'free_lin_orient'),swap=(2,'free_lin_swap'),
             plain=(2,'free_lin'),price=(2,'free_lin_bill'),
             bend=(2,'free_orient'),literal=(2,'pass_lin'),
             cash=(2,'pass_lin_cash'),wide=(12,'pass_lin'),
             reset=(12,'pass_lin_cash'),teach=(2,'free_lin_show'))


def run(folder,seed,steps=5200):
    file=folder/f'memory{seed}.csv'
    if file.exists():
        return
    start=time.monotonic()
    rows=[]
    for arm,model in METHODS.items():
        net=learn(seed,*model,steps=steps)
        stats=assess(net,seed)
        rows.append(dict(arm=arm,seed=seed,**stats))
    output(file,rows)
    print('finished',seed,round(time.monotonic()-start,1),flush=True)


if __name__=='__main__':
    p=argparse.ArgumentParser()
    p.add_argument('folder',type=Path)
    p.add_argument('--start',type=int,default=START)
    p.add_argument('--end',type=int,default=END)
    p.add_argument('--steps',type=int,default=5200)
    args=p.parse_args()
    args.folder.mkdir(exist_ok=True,parents=True)
    for index in range(args.start,args.end):
        run(args.folder,index,args.steps)
