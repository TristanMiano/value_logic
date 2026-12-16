"""Same inputs, alternate sign coding and batch placement."""
from pathlib import Path
import sys
import numpy as np
from threat7 import (game,split,interventions,train,pairs,votes,reader,predict,
                     stream,save,file,WORLDS)


def check(work,gname,seed):
    g,_,u,q=game(gname)
    fit,read,_,test=split(g,seed)
    ids=stream(gname,seed,2,0).permutation(read)[:512]
    y=u[:,6:7]
    truth=interventions(g,u[:,6:8],q[:,6:8])
    a,b,c=pairs(g,test)
    target=(y[a,0]-y[b,0])*c/2
    models={}
    for n in (12,16):
        scores=truth if n==12 else np.hstack((truth,truth[:,:4]))
        for align in (True,False):
            pred,h,z=train(g,seed,fit,scores,32,400,align,diagnostic=True)
            # Estimate on the same downstream cases as the main analysis.
            def trial(x):
                p=predict(g,x,reader(g,x,ids,y))
                return (target@votes(p,(a,b,c))).item()
            returns=np.array([[trial(h[j]),trial(z[j]),trial(g.scatter(pred[:,j:j+1])[:,:,0])]
                              for j in range(12)])
            models[n,align]=(returns,pred,h,z)
    reference=models[16,True][0]
    with np.load(file(work,gname,32,seed)) as f:
        np.testing.assert_allclose(reference,f["scores"][[3,4,1],0,:,0].T,atol=1.e-9)
    for (size,align),(x,f,h,z) in models.items():
        yield dict(game=gname,seed=seed,size=size,align=int(align),
             q=max(abs(f[:,j]+f[:,j+1]).max() for j in (8,10)),
             h=max(abs(u[j]-u[j+1]).max() for u in (h,z) for j in (8,10)),
             gap=max(abs(x[j]-x[j+1]).max() for j in (8,10)),
             err=abs(x-reference).max(),
             diff=x[0,2]-x[1,2],change=(x[0,2]-x[1,2])-(reference[0,2]-reference[1,2]))


def report(work,out):
    save(out/"twin_numerics.csv",[r for n in WORLDS for i in (101,104,113,115) for r in check(work,n,i)])


if __name__=="__main__":
    report(Path(sys.argv[1]),Path(sys.argv[2]))
