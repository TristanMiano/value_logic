"""Change the readout regularizer and pupil experience directly."""
import sys,time
from pathlib import Path
import numpy as np
from pawn import BOOK,values
from repair import (STEPS,study,path,diff,user_data,compare,ridge,fraction,cka,
                    torch,moments,START,RIVAL)

CASES=(('usual','corner'),('smooth','corner'),('small_linear','corner'),
       ('smooth','one_of_two'),('small_linear','one_of_two'),
       ('smooth','joint'),('small_linear','joint'))
TERMS=tuple(BOOK.index(z) for z in CASES)
SCHEDULES=('standard','shrink','separate','large')
Q=slice(2048,RIVAL)


def learn(work,i,role):
    for k,m in study(work,12,i,role,labeler=values,namespace=293050):
        if k==max(STEPS):
            return [m[j][list(TERMS)].contiguous() for j in range(1,4)]


def layer(x,y,t,first):
    a,b=diff(x),diff(y)
    scores=[]
    pos=cka(moments(x[:,Q,0]),moments(y[:,Q,0]))
    mov=cka(moments(a[:,Q]),moments(b[:,Q]))
    for key in SCHEDULES:
        h=1024 if key=='large' else 256
        start=1024 if key in ('separate','large') else 0
        reg=4. if first and key!='standard' else .15
        p=ridge(a[:,:h],t[:h],a[:,Q],reg=reg)
        q=ridge(b[:,start:start+h],t[start:start+h],b[:,Q],reg=reg)
        agreement=compare(p,q).mean(1)
        base=fraction(p,t[Q])
        peer=fraction(q,t[Q])
        scores.append(torch.stack((agreement,base,peer)))
    scores=torch.stack(scores)
    if not first:
        assert torch.equal(scores[0],scores[1])
    return torch.stack((pos,mov)).cpu().numpy(),scores.cpu().numpy()


def run(work,i):
    start=time.perf_counter()
    f=path(work,12,i)/'reread.npz'
    if f.exists():
        return
    t=user_data(work,12,i)['t']
    assert len(t[Q])==1280
    a=learn(work,i,'a')
    b=learn(work,i,'b')
    z,s=[np.stack(u) for u in zip(*(layer(a[j],b[j],t,j==0) for j in range(3)))]
    assert np.isfinite(z).all() and np.isfinite(s).all()
    with open(f.with_suffix('.partial'),'wb') as out:
        np.savez(out,conditions=CASES,geometry=z,students=s)
    f.with_suffix('.partial').replace(f)
    print(i,round(time.perf_counter()-start,2),flush=True)


if __name__=='__main__':
    for j in map(int,sys.argv[2:]):
        run(Path(sys.argv[1]),j)
