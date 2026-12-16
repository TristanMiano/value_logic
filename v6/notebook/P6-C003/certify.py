"""Check a deployed rounded GRU with integers only. No ML or external libraries.
If the graph closes, every finite word is covered by induction. An unresolved
interval or cap is never success. Use normal Python with assertions enabled.
"""
from collections import deque
from functools import lru_cache
import json
from pathlib import Path
import sys

if not __debug__:
    raise RuntimeError("Run with assertions on")
Q=1<<100


def up(n,d):
    return -((-n)//d)


def small_exp(i):
    """Enclose exp(-i/Q) in scale Q. Positive Taylor terms rounded outwards."""
    assert i>=0
    if not i:
        return Q,Q
    steps=max(0,i.bit_length()-Q.bit_length()+1)
    den=Q<<steps
    assert i<=den
    lo=hi=low=high=Q
    for j in range(1,21):
        low=low*i//(den*j)
        high=up(high*i,den*j)
        if j%2:
            lo,hi=lo-high,hi-low
        else:
            # The odd truncation is a lower bound and the next even one is upper.
            if j<20:
                lo+=low
            hi+=high
    lo,hi=max(0,lo),min(Q,hi)
    for _ in range(steps):
        lo,hi=lo*lo//Q,up(hi*hi,Q)
    assert 0<=lo<=hi<=Q
    return lo,hi


@lru_cache(maxsize=32768)
def sigmoid(i):
    lo,hi=small_exp(abs(i))
    lower,upper=Q*Q//(Q+hi),up(Q*Q,Q+lo)
    return (lower,upper) if i>=0 else (Q-upper,Q-lower)


def dot(a,b):
    assert len(a)==len(b)
    return sum(x*y for x,y in zip(a,b))


class Exact:
    def __init__(self,w,k):
        self.w=w
        self.k=k
        assert k in (1,2,4,8,16)
        self.mem={}

    def turn(self,h,symbol):
        if (h,symbol) in self.mem:
            return self.mem[h,symbol]
        w,k=self.w,self.k
        assert len(h)==16 and all(abs(a)<=k for a in h)
        def terms(j):
            a=w['gru.weight_ih_l0'][j][symbol]+w['gru.bias_ih_l0'][j]
            b=dot(w['gru.weight_hh_l0'][j],h)
            assert b%k==0
            return a,b//k+w['gru.bias_hh_l0'][j]
        result=[]
        for j in range(16):
            r=sigmoid(sum(terms(j)))
            z=sigmoid(sum(terms(j+16)))
            a,b=terms(j+32)
            # Proposal tanh(a + r*b). Round the argument outwards.
            low=a+min(t*b for t in r)//Q
            high=a+up(max(t*b for t in r),Q)
            n=(2*sigmoid(2*low)[0]-Q,2*sigmoid(2*high)[1]-Q)
            # The bilinear interpolation reaches its extrema on box corners.
            endpoints=[(Q-p)*y+p*(Q//k*h[j]) for p in z for y in n]
            lo,hi=min(endpoints),max(endpoints)
            nearest=(2*lo*k+Q*Q)//(2*Q*Q)
            if not ((2*nearest-1)*Q*Q<2*k*lo<=2*k*hi<(2*nearest+1)*Q*Q):
                raise ArithmeticError("unresolved or tied round")
            result.append(nearest)
        self.mem[h,symbol]=tuple(result)
        return tuple(result)

    def read(self,h,query):
        # Price input is (2j-15)/8. First layer scale 16 Q. Final 16 Q^2.
        w=self.w
        base=[16*b+dot(h,row[:16])*(16//self.k)
              for b,row in zip(w['read.0.bias'],w['read.0.weight'])]
        last=w['read.2.weight'][query]
        for j in range(16):
            layer=[max(0,v+2*(2*j-15)*row[16]) for v,row in zip(base,w['read.0.weight'])]
            yield dot(last,layer)+16*Q*w['read.2.bias'][query]


def verify(obj,cap=8192):
    assert obj['scale']==Q and obj['customers'] in (1,2)
    k=obj['grid']
    w=obj['coefficients']
    def integers(v):
        return all(map(integers,v)) if type(v) is list else type(v) is int
    assert all(map(integers,w.values()))
    machine=Exact(w,k)
    q=deque()
    for tag in range(4):
        h=(0,)*16
        for x in obj['prefix']+[6+tag]:
            h=machine.turn(h,x)
        q.append((tag,h,str(tag)))
    seen=set()
    minmargin=None
    while q:
        tag,h,word=q.popleft()
        if (tag,h) in seen:
            continue
        if len(seen)>=cap:
            raise ArithmeticError("state cap")
        seen.add((tag,h))
        for c in range(obj['customers']):
            want=(tag%2==0)^bool(c and obj['opposed'] and tag>=2)
            y=list(machine.read(h,c))
            assert len(y)==16
            if any((v>0)!=want for v in y):
                return False,len(seen),word
            low=min(map(abs,y))
            minmargin=low if minmargin is None else min(low,minmargin)
        q.append((tag^int(tag<2),machine.turn(h,4),word+'F'))
        q.append((tag^int(tag>=2),machine.turn(h,5),word+'R'))
    return True,len(seen),minmargin


def check_bounds():
    # Integral grid comparisons with elementary exact special cases and symmetries.
    assert small_exp(0)==(Q,Q)
    assert sigmoid(0)==(Q//2,Q//2)
    for j in range(1,100):
        lo,hi=sigmoid(j*Q//10)
        assert Q//2<lo<=hi<=Q and hi-lo<10**12
        assert sigmoid(-(j*Q//10))==(Q-hi,Q-lo)
    # 2.7182818284590452353 < e < 2.7182818284590452354
    lo,hi=small_exp(Q)
    assert lo*27182818284590452353<Q*10**19
    assert hi*27182818284590452354>Q*10**19


if __name__=='__main__':
    check_bounds()
    for path in sys.argv[1:]:
        case=json.loads(Path(path).read_text())
        result=verify(case)
        print(path,'success, vertices, min abs logit numerator or failed word',result)
        assert result[0] is True
    print("Checks passed.")
