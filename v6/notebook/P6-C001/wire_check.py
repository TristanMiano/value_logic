"""Separate interval audit. No imports of the training or line verifier.

Round every interval outward to a fixed denominator. Subdivide the query
interval until all output signs are determined or a counterexample is found.
"""
from pathlib import Path
from fractions import Fraction as Q
from itertools import product
import hashlib,csv,sys
import numpy as np

D=1<<72

def down(x):
    return (x*D).__floor__()
def up(x):
    return -down(-x)
def literal(a):
    return np.array([[down(Q(float(z))) for z in a],
                     [up(Q(float(z))) for z in a]],object)
def parameters(raw):
    result=[]
    for i in range(0,12,2):
        z=raw[i]
        den=max(float(x).as_integer_ratio()[1] for x in z.flat)
        v=np.array([int(Q(float(x))*den) for x in z.flat],object).reshape(z.shape)
        result.append((np.maximum(v,0),np.minimum(v,0),den,literal(raw[i+1].ravel())))
    return result

def apply(u,layers):
    for j,(pos,neg,den,bias) in enumerate(layers):
        lower=u[0]@pos+u[1]@neg
        upper=u[1]@pos+u[0]@neg
        u=np.stack((lower//den,-((-upper)//den)))+bias
        if j==0:
            u=np.maximum(u,0)
    return u

def test(x,q,layers,answer,lo=Q(-6,25),hi=Q(6,25),depth=0):
    ends=[[Q(float(a))+h*Q(float(b)) for a,b in zip(*q)] for h in (lo,hi)]
    bounds=np.array([[down(min(a,b)) for a,b in zip(*ends)],
                     [up(max(a,b)) for a,b in zip(*ends)]],object)
    msg=apply(bounds,layers[0:2])
    z=apply(np.concatenate((x,msg),axis=1),layers[2:4])
    lower,upper=apply(z,layers[4:])[:,0]
    if not answer:
        lower,upper=-upper,-lower
    if lower>0:
        return True,1
    if upper<0:
        return False,1
    assert depth<40,(lo,hi)
    mid=(lo+hi)/2
    # A small interval strictly on the wrong side suffices.
    for s in (lo,hi):
        if test_point(x,q,layers,answer,s):
            return False,1
    a,n=test(x,q,layers,answer,lo,mid,depth+1)
    if not a:
        return False,n
    b,m=test(x,q,layers,answer,mid,hi,depth+1)
    return b,n+m

def test_point(x,q,layers,answer,s):
    value=[Q(float(a))+s*Q(float(b)) for a,b in zip(*q)]
    bounds=np.array([[down(x) for x in value],[up(x) for x in value]],object)
    msg=apply(bounds,layers[0:2])
    h=apply(np.hstack((x,msg)),layers[2:4])
    l,u=apply(h,layers[4:])[:,0]
    return u<0 if answer else l>0

def verify(path):
    with path.with_suffix(".csv").open() as f:
        table=[r for r in csv.DictReader(f) if r["code"]=="nine" and r["arm"]=="buy_edge"]
    for flag in (0,1):
        rows=[r for r in table if int(r["all_checks"])==flag]
        if not rows:
            continue
        first=rows[0]
        with np.load(path.with_suffix("."+str(flag)+".npz"),allow_pickle=False) as a:
            seed=int(a["seed"])
            assert seed==int(first["seed"])
            base,tests=a["base"],a["tests"]
            w=[a["w"+str(i)] for i in range(12)]
        assert hashlib.sha256(b"".join(v.astype("<f8").tobytes() for v in [base,tests]+w)).hexdigest()==first["sha256"]
        # Reconstruct the stated conventional sensors from their frame.
        rot=np.stack((-base[2],-base[1]))/np.log(9.)
        assert np.max(abs(rot@rot.T-np.eye(2)))<1.e-12
        factors=np.array([[1 if i&(1<<j) else 1/9 for j in range(2)] for i in range(4)])
        assert np.max(abs(np.log(factors)@rot-base))<1.e-12
        assert np.max(abs(np.ones(2)@rot-tests[:,:,1,:]))<1.e-12
        for j,v in enumerate(((.9,.08),(1.,.03),(9.,.03))):
            assert np.max(abs(np.log([v,v[::-1]])@rot-tests[j,:,0,:]))<1.e-12
        layers=parameters(w)
        h=[apply(literal(x),layers[:2]) for x in base]
        counts=[0,0,0]
        leaves=0
        for i,k in product(range(4),range(2)):
            # normalized economic payoffs at center determine the required bit
            for op,j in [(0,None)]+list(product((1,2),range(4))):
                x=h[i] if j is None else apply(np.hstack((h[i],h[j])),layers[2:4])
                odds=factors[i] if j is None else factors[i]*factors[j]
                ratios=odds@np.exp(tests[op,k,0]@rot.T)
                vals=ratios*np.exp(np.array([-.24,0.,.24]))
                gains=np.minimum(vals,1.)/(1.+vals)-.25
                truth=gains[1]>0
                assert min(abs(gains))>.06 and ((gains>0)==truth).all()
                ok,num=test(x,tests[op,k],layers,truth)
                counts[op]+=int(ok)
                leaves+=num
        print(seed,counts,leaves)
        assert int(counts==[8,32,32])==flag
        assert all((n==m)==(float(first[tag+"_margin"])>0)
                   for n,m,tag in zip(counts,(8,32,32),("input","and","second")))
if __name__=="__main__":
    verify(Path(sys.argv[1]))
