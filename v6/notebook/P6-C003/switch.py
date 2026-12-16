"""When are two judgments enough to license a change in memory?"""
from precision import Q,W,START,advance,dot,check
from itertools import product
from collections import Counter
from concurrent.futures import ProcessPoolExecutor

if not __debug__:
    raise RuntimeError("Run with assertions on")


def classify(h):
    signs=[]
    for j in (0,15):
        p=(2*j-15)*Q//8
        units=[]
        for row,b in zip(W['read.0.weight'],W['read.0.bias']):
            l,r=dot(row,h+[(p,p)],b)
            units.append((max(0,l),max(0,r)))
        sig=[]
        for row,b in zip(W['read.2.weight'],W['read.2.bias']):
            l,r=dot(row,units,b)
            assert l>0 or r<0
            sig.append(l>0)
        signs.append(sig)
    if signs[0]!=signs[1]:
        return -1
    a,b=signs[0]
    return int(not a)+2*int(a!=b)


def rounded(h):
    z=[]
    for a,b in h:
        u=(a+Q//2)//Q
        assert u*Q-Q//2<a<=b<u*Q+Q//2
        z.append(u)
    return z


def branch(s):
    n=Counter()
    miss={}
    def go(h,w,b,u):
        t=len(w)
        def note(k,fail):
            n[t,k]+=int(fail)
            if fail:
                miss.setdefault((t,k),str(w))
        note('unmarked',True)
        note('false',t and classify(h)!=-1)
        if t==5:
            for l,r,c,j in check(h,0):
                want=b+(1-2*c)*u>j-7.5
                note('real',want!=(l>0))
                note('coarse',want!=(j<8))
                note('all',True)
        for i in range(4):
            f=advance(h,i+6)
            tag=classify(f)
            note('marked',True)
            note('unrecognized',tag<0)
            note('incorrect',tag>=0 and tag!=i)
            if tag==i:
                note('distinct',rounded(f)!=rounded(advance(START,i+6)))
        if 0<t<5:
            for j in range(6):
                go(advance(h,j),w+(j,),b+(j==0)-(j==1) if j!=4 else -b,
                   u+(j==2)-(j==3) if j!=5 else -u)
    if s<6:
        go(advance(START,s),(s,),int(s==0)-int(s==1),int(s==2)-int(s==3))
    else:
        go(START,(),0,0)
    return n,miss


if __name__=='__main__':
    counts=Counter()
    first={}
    with ProcessPoolExecutor(7) as pool:
        for n,m in pool.map(branch,range(7)):
            counts.update(n)
            for key,val in m.items():
                first.setdefault(key,val)
    for t in range(6):
        assert counts[t,'unmarked']==6**t and counts[t,'marked']==4*6**t
        print(t,{k:a for (i,k),a in counts.items() if i==t})
        print('examples',{k:v for (i,k),v in first.items() if i==t and k in
                           ('false','unrecognized','incorrect','distinct')})

def counterexamples():
    from certify import Exact
    machine=Exact(W,1)
    h=advance(advance(START,1),9)
    assert classify(h)==3
    x=tuple(rounded(h))
    y=machine.turn((0,)*16,9)
    assert x!=y
    for _ in (1,2):
        x=machine.turn(x,5)
        y=machine.turn(y,5)
    a=next(machine.read(x,0))
    b=next(machine.read(y,0))
    assert a>16*Q*Q and b<0
    print('RR, first customer at lowest price, direct vs by judgments',a/(16*Q*Q),b/(16*Q*Q))
    for i,n in [(0,18),(1,12)]:
        h=START
        for count in range(1,n+1):
            h=advance(h,i)
            assert classify(h)==(-1 if count<n else i)
        print('soft token, first false trigger',i,n)


if __name__=='__main__':
    counterexamples()
