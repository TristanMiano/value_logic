"""Known biological criterion, two invertibly related controllers, and replay."""
import numpy as np
from pathlib import Path
from clinic import law, observe, change, act, probe, paths


def controller(k,env,rng,style):
    f,l,b=law(k,env)
    R=np.linalg.qr(rng.normal(size=(k+1,k+1)))[0]
    if style=='compiled':
        rows=2*np.c_[b[:,0],l]-1
        p=dict(output=R.T[:,1:],base=np.zeros((1,k)))
        head='linear'
    else:
        rows=2*b-1
        A=np.vstack([np.ones(k),-np.eye(k)])
        p=dict(hidden=R.T@np.c_[A,-A],extra=np.zeros((1,2*k)),
               output=np.vstack([np.eye(k)]*2),base=-np.ones((1,k)))
        head='relu'
    h=rows@R
    p.update(rotate=R,manual=h,start=h[:1],truth=style,events=f)
    return p,head


def verify():
    rng=np.random.default_rng(414)
    for k in (2,4,6):
        for world in ('free','need','tool','loop'):
            f,y,b=law(k,world)
            for style in ('compiled','factor'):
                p,head=controller(k,world,rng,style)
                x=observe(p,paths(f,rng,12))
                assert np.array_equal(act(p,head,x)>0,np.repeat(y[:,None],12,axis=1))
                r=probe(p,head,x,0,b,f,y,x,rng)
                assert r['report']==1 and r['matched_both']==1
                if style=='factor':
                    assert r['copy_both']==1 and r['toggle_both']==1
                else:
                    assert r['copy_now']==.5 and r['copy_next']==1
                    assert r['orders_now']==1 and r['orders_next']==0
                    assert r['dual_both']==1
    print('rotated explicit and compiled controllers OK')


def compare(path):
    import torch
    from neural import Parents
    style,head,width,k,*_=path.stem.split('_')
    n=len(np.load(path)['state'])
    model=Parents(n,int(k),int(width),head,'cpu',97)
    state={key:value for key,value in np.load(path).items() if key!='batch_acc'}
    model.load_state_dict({k:torch.tensor(v) for k,v in state.items()})
    test=np.random.default_rng(52).integers(0,4*(1+int(k)),size=(n,100,36))
    with torch.no_grad():
        h=model.states(torch.tensor(test.transpose(0,2,1)))[:,-1]
        scores=model.read(h).numpy()
    err=[]
    for i,x in enumerate(test):
        p={key:z[i].astype(float) for key,z in state.items()}
        y=act(p,head,observe(p,x))
        err.append((np.abs(y-scores[i]).max(), ((y>0)!=(scores[i]>0)).sum()))
    print(path.name,'max difference, disagreements',np.max(err,axis=0))


if __name__=='__main__':
    import sys
    verify()
    for path in sys.argv[1:]:
        compare(Path(path))
