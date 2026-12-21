"""P7-C010. Independent paired schools, common probes and separate clients."""
import sys,time,os
from functools import partial
from pathlib import Path
from concurrent.futures import ProcessPoolExecutor
import numpy as np
from stone import random
from economy import boards,ROLES
from credit import find_task,extra,MENU

# Keys [0,100) for development only. No tests until hypotheses fixed.
# Shared test tape between pupils. Independent teacher data within pairs.
Train=12288
Probes=2048
Archive=1024
Study=1024
SEM=(0,1)


def src(root,key,tag):
    return Path(root)/'data'/f'{key}_{tag}.npz'


def seed(key,role):
    return int(random(int(key),int(role),65).integers(2**32))


def identity(o,k):
    # Save packed board coordinates for disjointness checks.
    b=len(o)
    pos=np.arange(b)[:,None]
    p=np.zeros(o.shape,np.uint8)
    p[pos,o[:,:k]]=1
    p[pos,o[:,k:(o.shape[1]+k)//2]]=2
    return np.packbits(np.column_stack([p==1,p==2]),axis=-1)


def save(root,key,tag,z):
    dest=src(root,key,tag)
    temp=dest.with_suffix('.writing.npz')
    np.savez(temp,**z)
    os.replace(temp,dest)


def practice(root,key,school,count=Train):
    discovery=boards(seed(key,school+10),13,9,Archive,raw=True)
    h=discovery['histogram']
    targets=discovery['demand']
    pupils=np.ones(16)
    # Exclude exact duplicate of the narrow teacher (alternating draw).
    pupils[8]=0.
    pupils/=pupils.sum()
    r,top,gap=find_task(h,targets,pupils)
    tossed=random(int(key),school,66).uniform(-1.,1.,8)
    z=boards(seed(key,school+20),13,9,count,extra=False,raw=True)
    y=extra(z,r,tossed)
    save(root,key,str(school),dict(graph=z['graph'],targets=y,
          genome=r,value=top,gap=gap,tossed=tossed,
          boards=identity(z['orders'],9),history=identity(discovery['orders'],9),
          attempts=z['attempts'],discovery=discovery['attempts']))


def generate(root,parts,key):
    start=time.perf_counter()
    if 'train' in parts:
        for school in SEM:
            if not src(root,key,str(school)).exists():
                practice(root,key,school)
    for j,(tag,n,k,count,pocket) in enumerate((
        ('pupil',13,9,2*Study,True),
        ('test',13,9,Probes,True),
        ('bigger',19,11,Probes,True),
        ('scattered',19,9,Probes,False),
        ('new',25,13,Probes,True))):
        if tag in parts and not src(root,key,tag).exists():
            z=boards(seed(key,j+30),n,k,count,pocket,raw=True)
            save(root,key,tag,dict(graph=z['graph'],demand=z['demand'],
                 extra=z['extra'],targets=z['targets'],histogram=z['histogram'],
                 attempts=z['attempts'],boards=identity(z['orders'],k),
                 truth=np.packbits(z['truth'],axis=-1)))
    return key,round(time.perf_counter()-start,2)


if __name__=='__main__':
    out=Path(sys.argv[1])
    (out/'data').mkdir(exist_ok=True,parents=True)
    parts=sys.argv[2].split(',')
    chunk=range(int(sys.argv[3]),int(sys.argv[4]))
    workers=int(sys.argv[5])
    task=partial(generate,out,parts)
    if workers==1:
        for i in chunk:
            print(*task(i),flush=True)
    else:
        with ProcessPoolExecutor(workers) as pool:
            for row in pool.map(task,chunk):
                print(*row,flush=True)
