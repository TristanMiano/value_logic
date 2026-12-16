"""Verify all net evidence totals for the corrected real functions, using integers only."""
from pathlib import Path
import json

if not __debug__:
    raise RuntimeError("Run with assertions on")

P=2**96
Q=2**64


def up(a,b):
    return -((-a)//b)


def exp_negative(x):
    """Given x/P >= 0, enclose P exp(-x/P)."""
    assert x>=0
    if x>=96*P:
        return 0,1
    # Write y=x/(512P). The normalized Taylor tail after 20 factors
    # is between 0 and 1 by the alternating series test for 0<=y<1/4.
    lo,hi=0,P
    for j in range(20,0,-1):
        den=512*j*P
        lo,hi=P-up(x*hi,den),P-(x*lo)//den
    assert 0<=lo<=hi<=P
    for _ in range(9):
        lo,hi=(lo*lo)//P,up(hi*hi,P)
    return lo,hi


def silu(x,y):
    assert x<=y
    l,h=exp_negative(abs(x))
    # SiLU(t) = max(t,0) - |t| exp(-|t|)/(1+exp(-|t|)).
    v=max(0,x)
    return v-up(abs(x)*h,P+h)-2*(y-x),v-(abs(x)*l)//(P+l)+2*(y-x)


def layer(w,key):
    a,b,c,d=[w[key+'.'+name] for name in ['0.weight','0.bias','2.weight','2.bias']]
    assert len(a)==len(b)==len(c)==12 and len(d)==1
    return a,b,c,d[0]


def value(block,interval):
    a,b,c,d=block
    x,y=interval
    lo=hi=d*P
    for u,bias,v in zip(a,b,c):
        r,s=sorted((u*x,u*y))
        j,k=silu((r+bias*P)//Q,up(s+bias*P,Q))
        l,h=sorted((v*j,v*k))
        lo+=l
        hi+=h
    return lo//Q,up(hi,Q)


def odd(block,x,y):
    l,h=value(block,(x,y))
    j,k=value(block,(-y,-x))
    return (l-k)//2,up(h-j,2)


def verify(w):
    u,v=layer(w,'phi'),layer(w,'post')
    x,y=odd(u,P,P)
    a,b,c,_=v
    t=sum(i*j for i,j in zip(a,c))
    lo,hi=sorted((x*t,y*t))
    assert lo>0 or hi<0
    # odd(post)(n*d) = n*d*dot(a,c)/2 plus an error of at most
    # 2*sum |b_i*c_i|, all coefficient products have denominator Q^2.
    margin=min(abs(lo),abs(hi))
    firstlo,firsthi=odd(v,x,y)
    bound=4*P*sum(abs(i*j) for i,j in zip(b,c))
    tail=1+(bound+2*Q*Q*max(abs(firstlo),abs(firsthi)))//margin
    assert tail*margin>bound+2*Q*Q*max(abs(firstlo),abs(firsthi))
    failure=None
    lowest=firstlo
    ceiling=firsthi
    index=1
    for n in range(1,tail):
        l,h=odd(v,n*x,n*y)
        assert l>0 or h<0
        if l<lowest:
            index=n
        lowest=min(lowest,l)
        ceiling=min(ceiling,h)
        if h<0 and failure is None:
            failure=n
    if hi<0 and failure is None:
        failure=tail
    if failure is None:
        # Convert price .40 times output to hundredths of one cent.
        assert 4000*lowest//P==4000*ceiling//P
        return tail,'positive',None,(4000*lowest//P,index)
    return tail,'positive' if lo>0 else 'negative',failure,None


def check():
    obj=json.loads(Path(__file__).with_name('odd.json').read_text('ascii'))
    assert obj['denominator']==Q and sorted(obj['models'])==list(map(str,range(84100,84116)))
    total=0
    for seed,w in obj['models'].items():
        assert all(type(n) is int for row in w.values() for n in row)
        t,sign,first,floor=verify(w)
        print(seed,'from',t,sign,'first failure',first,'price interval index and minimizing candidate',floor)
        total+=first is None
    print('All counts:',total,'of',len(obj['models']))


if __name__=='__main__':
    check()
