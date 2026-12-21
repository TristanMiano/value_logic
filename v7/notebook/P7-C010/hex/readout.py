"""P7-C010. Joint probes for counterfactual fees and separate heads."""
from pathlib import Path
import sys,time
import numpy as np
from objective import ARM,RULES,WAYS,LESSONS,evaluator,ten,torch,MENU
from academy import weights
from metrics import clients,runset,own,economic,ridge,accuracy,read_score,sim
from watch import pupils,path,store

KEYS=tuple(range(200,264))
LIFE=(128,1024)
WIDTHS=(24,112)
LAWS=('test','bigger')


def project(u,w):
    # Leading directions selected from pupil action differences without labels.
    a=u[:,:,:256,0]-u[:,:,:256,1]
    cov=a.double().transpose(-1,-2)@a.double()
    q=torch.linalg.eigh(cov)[1][...,-w:].float()
    return q.unsqueeze(2)


def evaluate(root,key,w,j,ps,c,s,train,htrain,law,heads):
    data=clients(root,key,law)
    x,g=runset(ps,c,s,data)
    ids=[MENU.index(m) for m,_ in ARM]
    actual=data[-1][:,ids]
    y=data[2]
    read=own(g,actual)
    # Standardize error by the within-board scale of the true prices.
    d=g-g.mean(-1,keepdim=True)
    goal=actual-actual.mean(-1,keepdim=True)
    rmse=(d-goal).square().mean((2,3)).sqrt()
    denom=goal.square().mean((2,3)).sqrt()
    level=actual.mean(-1)
    aux=(x[-1].mean(-2)@heads[0].reshape(2,-1,w,1)).squeeze(-1)
    aux=aux+heads[1].reshape(2,-1,1)
    v=aux*ten(s)[...,None]+ten(c)[...,None]
    base=g.mean(-1)
    for l,(name,way) in enumerate(ARM):
        if way=='side':
            base[:,l]=v[:,l]
    z={'skill':read['skill'],'best':read['best'],'pair_own':read['agree'],
       'own_top':read['top'],'err':rmse/denom,'level':(base-level).square().mean(-1).sqrt()}
    results=[]
    for u,r in zip(htrain,x):
        layer=pupils(u,train[2],r,y,256)
        for nm,f in (('board',r.mean(-2)),('delta',r[...,0,:]-r[...,1,:])):
            layer[nm]=sim(f[0],f[1])
            # Effect of the scoring change holding even initialization fixed.
            start=f[:,[i-i%len(WAYS) for i in range(len(ARM))]]
            layer[nm+'_original']=sim(f,start)
        results.append(layer)
    z.update({k:torch.stack([v[k] for v in results]) for k in results[0]})
    u,r=htrain[-1],x[-1]
    def gain(a,b,ridge_parameter):
        return accuracy(read_score(b,ridge(a,train[2],256,ridge_parameter)),y)[0]
    if w>24:
        p=project(u,24)
        z['pca']=gain(u@p,r@p,.08)
        z['short']=gain(u[...,:24],r[...,:24],.08)
    else:
        z['pca']=z['short']=z['score'][-1]
    z['fixed']=gain(u,r,.08*(w/24.))
    store(path(root,key,w,j,law,'monitor'),z)


@torch.no_grad()
def test(root,key,w,j,laws):
    ps,c,s,n=weights(root,key,w,j,'price')
    assert tuple(n)==LESSONS
    with np.load(Path(root)/'price'/f'{key}_{w}_{j}.npz') as f:
        heads=[ten(f[f'arr_{i}']) for i in (8,9)]
    train=clients(root,key,'pupil')
    htrain,_=runset(ps,c,s,train)
    for law in laws:
        evaluate(root,key,w,j,ps,c,s,train,htrain,law,heads)


if __name__=='__main__':
    out=Path(sys.argv[1])
    for key in range(int(sys.argv[2]),int(sys.argv[3])):
        start=time.perf_counter()
        for w in WIDTHS:
            for j in LIFE:
                test(out,key,w,j,LAWS)
        print(key,round(time.perf_counter()-start,2),flush=True)
