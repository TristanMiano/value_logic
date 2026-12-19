"""Infer district interests without knowing their exposures."""
from bills import *
from itertools import combinations

L=6


def quote(x,bits):
    # Bisection over [-4,4], use the lower side at an exact offered tie.
    return 2*read(x/2,bits)


def complete(z,bits):
    # z[m,i,j] is i's reconstructed valuation of keeping the rule in j.
    # The diagonal contains the local term in addition to any external one.
    m=len(z)
    diag=np.diagonal(z,axis1=1,axis2=2)
    p=np.arange(m)
    keep={code:np.empty_like(diag) for code in
          ['same','one','two','first','choose','rank']}
    for j in range(L):
        others=[i for i in range(L) if i!=j]
        # equal exposure mean
        keep['same'][:,j]=z[:,others,j].mean(1)
        i1,i2=np.array([(a,b) for a in others for b in others if a!=b]).T
        pivot=z[:,i1,i2]
        k=np.argmax(abs(pivot),axis=1)
        a,b=i1[k],i2[k]
        den=z[p,a,b]
        v1=z[p,j,b]*z[p,a,j]/np.where(den==0.,1.,den)
        v1=np.where(den==0.,0.,v1)
        best=abs(den)
        keep['one'][:,j]=v1
        i1,i2,i3,i4=np.array([(a,b,c,d) for a,b in combinations(others,2)
                         for c,d in combinations(others,2) if len({a,b,c,d})==4]).T
        minors=z[:,i1,i3]*z[:,i2,i4]-z[:,i1,i4]*z[:,i2,i3]
        k=np.argmax(abs(minors),axis=1)

        def predict(q):
            x1,x2,y1,y2=i1[q],i2[q],i3[q],i4[q]
            r1=z[p,x1,j]
            r2=z[p,x2,j]
            b1=z[p,x2,y2]*r1-z[p,x1,y2]*r2
            b2=z[p,x1,y1]*r2-z[p,x2,y1]*r1
            t=minors[p,q]
            t0=np.where(t==0.,1.,t)
            return np.where(t==0.,v1,(z[p,j,y1]*b1+z[p,j,y2]*b2)/t0)

        keep['first'][:,j]=predict(0)
        v2=predict(k)
        keep['two'][:,j]=v2
        e=12./(2**bits)
        need=abs(minors[p,k])>4*e*best+2*e*e
        keep['choose'][:,j]=np.where(need,v2,v1)
        keep['rank'][:,j]=need
    return keep


def summarize(actual,pred,scale):
    # actual under the proposed assignment and private premium nested in bid
    x=np.clip(pred,-scale,scale)
    wrong=(x>PRICE)!=(actual>PRICE)
    return dict(wrong=wrong.mean(),loss=(abs(actual-PRICE)*wrong).mean(),
                yes=(x>PRICE).mean(),want=(actual>PRICE).mean(),
                mae=abs(x-actual).mean(),low=(abs(x-actual)>.05).mean())


def compare(seed,dna,env,mode,rng):
    p=panel(dna,16,env)
    x,base,cap,quarter,_=prices(p,env)
    size=len(x)
    _,_,_,D,bend=value_data(p,env)
    w=SHARE*(1-env[:,2])
    service=x*D/L-w*x*x*bend/L**2
    main=.5*service+.5*cap
    # Regions have different stakes and contributions to each type of service.
    # The second channel takes the complementary share of each region's stakes.
    exposure=rng.uniform(.25,1.75,(size,L))
    frac=rng.uniform(.02,.98,(size,L))
    one=rng.uniform(.02,.98,(size,L))
    two=rng.uniform(.02,.98,(size,L))
    if mode=='single':two=one
    if mode=='band':two=.85*one+.15*two
    z=(exposure*main[:,None])[:,:,None]*(frac[:,:,None]*one[:,None,:]+
                                         (1-frac[:,:,None])*two[:,None,:])
    y=base[:,None]+rng.integers(5,size=(size,L))*.25*x[:,None]**2
    if mode=='local':
        # Same price for everyone, two fundamentally different interests.
        y=np.tile(base[:,None]+.80*x[:,None]**2,(1,L))
        other=y-.60*x[:,None]**2
    output=[]
    for bits in [10,14]:
        ballots=z+np.eye(L)[None]*y[:,:,None]
        own=np.diagonal(ballots,axis1=1,axis2=2)
        alone=quote(own,bits)
        both=quote((ballots+own[:,None,:])*.5,bits)
        a=2*both-alone[:,None,:]
        approaches=complete(a,bits)
        second=approaches.pop('rank').mean()
        for tag,v in approaches.items():
            inferred=alone-v
            row=dict(index=seed,model=mode,bits=bits,method=tag,detected=second)
            row.update(summarize(y,inferred,-base[:,None]))
            if mode=='local':
                alt=summarize(other,inferred,-base[:,None])
                row.update(tricked=alt['wrong'],miss=alt['loss'])
            else:row.update(tricked=0.,miss=0.)
            output.append(row)
    return output


def one_trial(seed):
    dna=evolve(seed,16,20,20,np.array([3072]),1.)[-1]
    env=panels(seed+840000,160)[1]
    return [z for mode in ['single','double','band','local']
            for z in compare(seed,dna,env,mode,np.random.default_rng(seed+710000))]


def run(out,start,n,workers):
    from concurrent.futures import ProcessPoolExecutor
    import pandas as pd
    path=Path(out)
    path.mkdir(parents=True,exist_ok=True)
    keys=np.arange(start,start+n)
    with ProcessPoolExecutor(max_workers=workers) as pool:
        rows=[x for group in pool.map(one_trial,keys.tolist()) for x in group]
    z=pd.DataFrame(rows)
    z.to_csv(path/'district.csv',index=False)
    avg=z.drop(columns='index').groupby(['model','bits','method'],sort=False).mean()
    table(out,'district_read',avg.reset_index().to_dict('records'))
    return z,keys


if __name__=='__main__':run(sys.argv[1],*map(int,sys.argv[2:]))
