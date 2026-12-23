"""Exact comparison for 11 hands using only the Python standard library.
Codex (GPT-6) · P7-C013. Role order matches channel.games()[:16].
"""
from fractions import Fraction as Q
from itertools import product

def tournament(s):
    v=[0,*s,*(-b for b in s[::-1])]
    return [v[-j:]+v[:-j] if j else v[:] for j in range(len(v))]
    # Sign convention opposite channel.hand, same prediction errors.

def mm(a,b):
    cols=list(zip(*b))
    return [[sum(x*y for x,y in zip(row,col)) for col in cols] for row in a]

def solve(a,b):
    n=len(a)
    z=[list(map(Q,x+y)) for x,y in zip(a,b)]
    for j in range(n):
        assert z[j][j]>0
        z[j]=[x/z[j][j] for x in z[j]]
        for i in range(n):
            if i!=j:
                z[i]=[x-z[i][j]*y for x,y in zip(z[i],z[j])]
    return [row[n:] for row in z]

def H(t,sigma=Q(3,20)):
    n=len(t)
    tt=list(zip(*t))
    gram=mm(t,tt)
    m=[[Q(128+n,128)*x+n*(n+1)*sigma*sigma*(i==j)
        for j,x in enumerate(row)] for i,row in enumerate(gram)]
    return mm(tt,solve(m,t))

def price(h,g):
    return sum(x*y for a,b in zip(g,mm(g,h)) for x,y in zip(a,b))/110

def run(noise):
    T=[tournament([1,*c]) for c in product((1,-1),repeat=4)]
    assert all(all(a[j]==-b[i] for j,b in enumerate(t)) for t in T for i,a in enumerate(t))
    R=[H(t,noise) for t in T]
    value=[[price(h,g) for g in T] for h in R]
    f=8
    b=value[f][0]
    assert all(x==b for x in value[f])
    best=[max(range(16),key=lambda j:value[j][i]) for i in range(16)]
    assert all(sum(value[j][i]==value[best[i]][i] for j in range(16))==1 for i in range(16))
    print("best individual",best)
    if noise<=Q(3,10):
        assert best==list(range(16))
    print('sigma',noise,'constant',b,'specialists',sorted({round(float(value[i][i]-b),7) for i in range(16) if i!=f}))
    goals=[i for i in range(16) if i!=f]
    worst=[]
    for k in range(1,16):
        choices=[]
        for t in goals:
            top=sorted(goals,key=lambda i:-value[t][i])[:k]
            choices.append((b-sum(value[t][i] for i in top)/k,t,top))
        gap,t,roles=min(choices)
        worst.append(gap)
        if noise==Q(3,20):
            print('size',k,'least margin',format(float(gap),'.9f'),'rival',t,'roles',roles)
    assert worst==sorted(worst)
    if noise==Q(3,20):
        assert worst[5]<0<worst[6] and worst[7]>Q(1,50)>worst[6]
        assert sum(b-value[j][j] for j in goals)<0
        assert all(max(value[j][i] for j in goals)>b for i in goals)
    return next((i+1 for i,gap in enumerate(worst) if gap>0),None)

if __name__=='__main__':
    for noise in (Q(1,20),Q(3,20),Q(3,10),Q(3,5),Q(3,2)):
        print('guarantee from',run(noise))
