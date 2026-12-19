"""Exploratory mechanism check prompted by the result on posted prices."""
from market import np,prices,matrix,HOUSES,meanrow,table,CASES,N
from pathlib import Path
import sys


def diagnostics(d):
    p=d['world']@HOUSES.T
    v=p[:,:,:,None,:]-p[:,:,:,:,None]
    q=np.median(v,axis=2)
    h=prices(p,np.zeros((len(p),3)))
    curves=[]
    for j in [0,1,3]:
        # upper margin to a destination everyone can reach, or least
        # outgoing margin across current positions
        a=q-h[:,:,j,None,:]+h[:,:,j,:,None]
        sink=np.min(a+np.eye(N),axis=-2).max(-1)
        leave=np.max(a,-1).min(-1)
        tol=np.maximum(sink,leave)-.003
        for step in (60,300,1200):
            y=matrix(d['bid'+str(step)][6])
            err=np.max(abs(y-q[:,None]),(-1,-2))
            corrected=y-h[:,None,:,j,None,:]+h[:,None,:,j,:,None]
            direct=np.min(corrected+np.eye(N),axis=-2).max(-1)
            exit=np.max(corrected,-1).min(-1)
            self_h=y.mean(-2)
            self_leaves=(y-self_h[...,None,:]+self_h[...,:,None]).max(-1).min(-1)
            obs=dict(sink=sink,escape=leave,maximum_error=err,certified=(err<tol[:,None]),
                     all_in=direct>.003,all_out=exit>.003,own=self_leaves>.003)
            curves.append((step,j,obs))
    return curves


def main(work,first,count,batch):
    all_d={}
    for n in range(first,first+count,batch):
        with np.load(work/f'choices_{n}_16.npz') as d:
            for t,j,dct in diagnostics(d):
                for k in range(len(CASES)):
                    all_d.setdefault((t,j,k),[]).append({name:value[...,k].mean() for name,value in dct.items()})
    rows=[]
    for (t,j,k),a in all_d.items():
        rows.append(meanrow({key:[d[key] for d in a] for key in a[0]},step=t,
                    market={0:'flat',1:'mean',3:'projection'}[j],case=CASES[k]))
    table(work,'residual',rows)


if __name__=='__main__':
    main(Path(sys.argv[1]),*map(int,sys.argv[2:]))
