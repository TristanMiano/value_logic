"""Independent vocabulary experiment, comparisons measured after training."""
from pathlib import Path
import sys
import numpy as np
from school import train, iterative, columns
from inquiry import learn, extend
from meter import Site, Lab, check, audit

def probes(site,seed,number=4096):
    """New sequences of single events in a mixture of directions."""
    rng=np.random.default_rng(seed)
    width=2*site.k*site.k
    t=rng.integers(0,width+1,size=number)
    p=rng.uniform(.15,.85,size=(number,1))
    words=(rng.random((number,width))<p).astype('i')
    words[np.arange(width)[None,:]>=t[:,None]]=2
    true=np.zeros(number,dtype='i')
    for x in words.T:
        true=site.go[true,x]
    return words,true


def predict(lab,model,words):
    p=np.zeros(len(words),dtype='i')
    go=np.column_stack([np.array(model.go,dtype='i')[:,lab.basic],np.arange(len(model.go))])
    for x in words.T:
        p=go[p,x]
    return p


def assess(lab,m,words,true):
    site=lab.site
    p=predict(lab,m,words)
    refs=np.array([lab.run(w) for w in m.words])
    assert len(set(refs))==len(refs)
    take=lab.role=='take'
    ask=site.d if take else site.r
    opp=site.r if take else site.d
    now=ask[refs[p]]
    go=np.array(m.go,dtype='i')[:,lab.basic[int(not take)]]
    after=np.arange(len(go))
    for _ in range(site.k):
        after=go[after]
    other=~ask[refs[after[p]]]
    # Other side's incentive derived from this school's private forecast.
    # Price a choice between a prediction and the opposite answer.
    err=(now!=ask[true]).mean()
    far=(other!=opp[true]).mean()
    unresolved=site.s[true]
    missing=(now|other).mean()-1+unresolved.mean()
    return err,far,missing,(refs[p]==true).mean()


def stop(lab,limit,mode,seed,caps):
    """Last complete decision rule available at the query budget."""
    ask=lab.counter()
    if mode in ('market','local','pulse','feedback'):
        steps=train(lab.letters,ask,mode,2*limit**2 if mode=='market' else limit+1,seed,caps)
        for m,a,b,t,q in steps:
            yield m,a,b,t,q,np.nan,np.nan
        return
    if mode in ('repeat','scatter'):
        it=iterative(lab.letters,ask,mode,limit,seed)
    elif mode=='extend':
        it=extend(lab.letters,ask,limit,seed)
    else:
        it=learn(lab.letters,ask,mode.split('-')[0],limit+2,seed,int(mode.split('-')[1]))
    index=0
    last=None
    for m,a,b,t,z in it:
        if last is not None:
            while a>caps[index]:
                yield last
                index+=1
                if index==len(caps):
                    return
        count=z if isinstance(z,int) else len(z)
        shape=0
        extent=0
        if not isinstance(z,int):
            for suffix in z[1:]:
                path=sum((lab.moves[u] for u in suffix),())
                if path and all(x==int(lab.role=='park') for x in path):
                    shape+=1
                    extent=max(extent,len(path))
        last=(m,a,b,t,count,shape,extent)
    while index<len(caps):
        yield last
        index+=1


def fit(site,role,seed,design,caps,modes,number=4096):
    lab=Lab(site,role,seed,bundles=design)
    words,true=probes(site,seed+34000,number)
    out=[]
    for mode in modes:
        curve=[]
        old=None
        for m,a,b,t,q,shape,extent in stop(lab,site.k,mode,seed+1827,caps):
            if m is not old:
                edge,rent,exact,dist=check(lab,m,False)
                # Here the reachable station model is minimal by Prop. 3.
                exact=int(edge==1)
                e,f,miss,hit=assess(lab,m,words,true)
            curve.append([len(m.words),a,b,q,edge,rent,exact,e,f,miss,hit,shape,extent])
            old=m
        out.append(curve)
    return np.array(out),lab


FIELDS=('classes','bills','length','tests','edge','billed','exact','own','other','gap','hit','direct','stretch')
MODES=('market','local','pulse','feedback','guess-64','first-64','max-64','first-0','extend','repeat')
CAPS={6:[3000,8000,16000,32000],8:[12000,30000,64000,106000]}


def run(work,k,ix):
    site=Site(k)
    a=[]
    moves=[]
    for j,role in enumerate(['take','park']):
        seed=int(np.random.SeedSequence([112824,k,ix,j]).generate_state(1)[0])
        r,lab=fit(site,role,seed,3,CAPS[k],MODES)
        a.append(r)
        moves.append([''.join(map(str,x)) for x in lab.moves])
    dest=Path(work)/'class'
    dest.mkdir(exist_ok=True)
    np.savez(dest/f'{k}-{ix}.npz',a=a,moves=moves,fields=FIELDS,modes=MODES,caps=CAPS[k])


if __name__=='__main__':
    work,k,*keys=sys.argv[1:]
    for x in keys:
        run(work,int(k),int(x))
