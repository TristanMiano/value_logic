"""Best action conditional on a rounded report, population bounds and lower rules.
P7-C013, Codex (GPT-6). Uses cyclic symmetry of the messages and game.
"""
import numpy as np
from channel import reader,games
T=games()[:16]
W,F=T[0],T[8]

def canon(z,q):
    """z in [-q,q]. One key and index of first entry of its least cyclic rotation."""
    n,d=z.shape
    b=2*q+1
    key=np.zeros(n,dtype=np.int64)
    high=b**(d-1)
    assert int(high)*b < 2**63
    for a in z.T: key=b*key+a+q
    code=key.copy()
    ix=np.zeros(n,dtype=np.int32)
    for j in range(d-1):
        key=b*(key-(z[:,j]+q)*high)+z[:,j]+q
        low=key<code
        ix[low]=j+1
        code[low]=key[low]
    return code,ix

def aligned(z,a,q):
    code,ix=canon(z,q)
    v=np.take_along_axis(a,(ix[:,None]+np.arange(a.shape[1]))%a.shape[1],axis=1)
    # Constant reports have uniform conditional opponent. The integer code
    # has no distinguished origin. Give it known payoff zero everywhere.
    v[(z==z[:,:1]).all(axis=1)]=0
    return code,v

def table(x,t=T[0],g=W,q=2):
    # score j is an integer multiple of 1/q, ties rounded to even
    y=np.rint((x@t.T)*(q/128)).astype(np.int64)
    return aligned(y,x@g.T,q)

def pool(code,v):
    ix=code.argsort()
    k,i,c=np.unique(code[ix],return_index=True,return_counts=True)
    sums=np.add.reduceat(v[ix],i,axis=0)
    return k,c,sums

def empirical(code,v):
    return pool(code,v)[2].max(axis=1).sum()/(139*len(code))

def linear(x,t,g=W,q=2):
    y=np.rint((x@t.T)*(q/128))/q
    scores=np.round(y@reader(t)@g.T,9)
    best=scores==scores.max(axis=1,keepdims=True)
    return np.mean(((x@g.T)*best).sum(axis=1)/best.sum(axis=1))/139

def counts(rng,n):
    return rng.multinomial(128,rng.dirichlet(np.ones(11),size=n))

def pilot():
    rng=np.random.default_rng(13024000)
    x=counts(rng,262144)
    for q in (1,2,4):
        for name,t in [('W',W),('F',F)]:
            code,v=table(x,t,q=q)
            k,c,h=pool(code,v)
            print(name,q,len(c),round((h.max(axis=1).sum()/139/len(x)),6),
                  round(linear(x,t,q=q),6),
                  'increasing n', [round(empirical(code[:n],v[:n]),6) for n in (8192,65536)])
if __name__=='__main__':
    pilot()
