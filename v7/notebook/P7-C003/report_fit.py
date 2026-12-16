"""Fresh owner-manager cohorts. P7-C003 · Codex (GPT-6)."""
from pathlib import Path
import sys
import numpy as np
from reports import pupils,run,values

AGES=(0,8,64,256,512,1024)
N=128
SEED=4756103
JOBS=[(12,c,1,'pay',None) for c in [0,.15,.20,.25,.30,.36,.42]]
JOBS+=[(12,.30,1,'optimal',None),(12,.30,-1,'pay',None),
       (4,.30,1,'pay',None),(48,.30,1,'pay',None),
       (12,.30,1,'pay','third'),(12,.30,1,'pay','shift')]


def execute(work,index):
    width,c,t,kind,offset=JOBS[index]
    records={}
    for j,model in run(N,SEED,width,c,teacher=t,kind=kind,bonus=offset,full_warm=False):
        if j in AGES:
            records[str(j)]=values(model,N)
        if j==1024:
            np.savez(work/f'report_net_{index}.npz',
                     **{k:v.detach().numpy() for k,v in model.named_parameters()})
    np.savez(work/f'report_{index}.npz',**records)
    print(index,flush=True)


if __name__=='__main__':
    pupils()
    for i in list(map(int,sys.argv[2:])) or range(len(JOBS)):
        execute(Path(sys.argv[1]),i)
