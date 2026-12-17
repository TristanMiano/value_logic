"""From the opening, play for the job or temporarily for paired control."""
from pathlib import Path
import sys,time
import numpy as np
from opening import MENU,GUESTS,TASKS,builders,games,S

OPPONENTS=('script','joint','opposed','small','tactical','reserve')
TIMES=('start','middle','late')
CASES=tuple((kind,label) for label in MENU[:-1] for kind in TIMES)+(
        ('all','mobility'),('all','uniform'))
D=len(CASES)
R=len(OPPONENTS)


def scales(n):
    return np.repeat([float(n*n),4*(n-1),4,n*n+4*n],2)


def plans(n):
    threshold=dict(start=n*n,middle=n*n//3,late=7,all=n*n)
    agenda=[]
    for phase,label in CASES:
        for op in OPPONENTS:
            rival=-2 if op=='script' else len(MENU)+GUESTS.index('joint' if op=='reserve' else op)
            for aim in range(S):
                me=-1 if label=='uniform' else MENU.index(label)
                agenda.append((me,rival,aim,threshold[phase],7 if op=='reserve' else n*n))
    return np.array(agenda,dtype=np.int32)


def run(work,n,i,repeats):
    folder=work/'tour'/str(n)
    file=folder/f'{i}_{repeats}.npz'
    if file.exists():
        return
    before=time.perf_counter()
    folder.mkdir(parents=True,exist_ok=True)
    p=builders(work,n,i)
    rng=np.random.default_rng([4349,n,i])
    seeds=rng.integers(0,2**32-1,size=repeats,dtype=np.int64)
    schedule=plans(n)
    t=games(n,schedule,p,repeats,seeds).reshape(D,R,S,repeats,4)
    assert (t[...,3]>=4).all() and (t[...,3]<=n*n-4).all()
    assert np.all(np.sign(t[...,1])==t[...,2])
    assert np.all(t[:,:,0,:,0]==t[:,:,0,:,1]) and np.all(t[:,:,1,:,0]==-t[:,:,1,:,1])
    temp=file.with_suffix('.partial')
    with open(temp,'wb') as f:
        np.savez(f,agenda=schedule,players=CASES,opponents=OPPONENTS,
                 tasks=TASKS,returns=t,seeds=seeds)
    temp.replace(file)
    print(n,i,t[...,0].size,round(time.perf_counter()-before,2),flush=True)


if __name__=='__main__':
    for x in map(int,sys.argv[3:]):
        run(Path(sys.argv[1]),8 if x<1000 else 12,x%1000,int(sys.argv[2]))
