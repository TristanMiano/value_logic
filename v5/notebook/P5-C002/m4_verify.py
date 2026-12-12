"""Exact check using the aggregate M4 witness only. Standard library. P5-C002."""
from fractions import Fraction as F
from itertools import combinations
import json
from math import isqrt
from pathlib import Path


FILES = tuple(range(64))


def questions(name):
    # A mask stores the set whose parity is tested. Equality and its complement
    # give identical variance and distance. Duplicating the anchor gives 1/6.
    pairs = [(1<<i)+(1<<j) for i,j in combinations(range(6),2)]
    if name=="direct":
        return [1<<j for j in range(6)]
    if name=="agree":
        return pairs
    assert name=="anchor"
    return pairs+[1]*3


def boxes(P,lam,v,y,W,n):
    """Envelope at each distance h/W, for radius in [a/n,(a+1)/n]."""
    out = {}
    T = W*n*n
    for h in range(W+1):
        D = h*n*n
        z = isqrt(D//W)
        table = []
        for a in range(n):
            small = max(0,W*a*a-D,W*max(0,z-a-1)**2)
            large = min(W*(a+1)**2+D,2*T-W*a*a-D)
            assert 0<=small<=large
            table.append((small,large))
        out[h] = table
    return out


def verify(P,data,case,n):
    qmask = questions(case["market"])
    W = len(qmask)
    j = 1 if case["target"]=="panel" else 2
    K = 6 if j==1 else 1
    train,held = data["calibration"],data["held"]
    for group,amount in [(train,13800),(held,9200)]:
        assert len(group)==64 and sum(x[0] for x in group)==amount
        assert all(0<=x[1]<=6*x[0] and 0<=x[2]<=x[0] for x in group)
    mu = F(sum(x[j] for x in train),K*13800)
    v = [round(P*(F(2*x[j],K)+mu)/(2*x[0]+1)) for x in train]
    q = [F(2*x[0]+1,2*13800+64) for x in train]
    assert sum(q)==1
    # Twice tolerated loss is one tenth the blind error.
    D = F(0)
    for mask in qmask:
        z = sum(q[i] for i in FILES if (mask&i).bit_count()%2)
        D += z*(1-z)/(10*W)

    y,lam,price = case["y"],case["lam"],case["audit"]
    assert min(y)>=0 and lam>=0 and price>=0
    # Squared distances depend only on the xor of the file indices.
    dist = [sum((mask&i).bit_count()%2 for mask in qmask) for i in FILES]
    # Check the universal reader's price intervals always meet, with integer prices.
    for i,jj in combinations(FILES,2):
        excess = ((v[i]-v[jj])**2*W-P*(lam*dist[i^jj]+(y[i]+y[jj])*W))
        assert max(excess,0)**2<=4*W*W*P*P*y[i]*y[jj]
    T = W*n*n
    limits = boxes(P,lam,v,y,W,n)
    bill = F(price,P)*D
    base = F(0)
    MEAN = F(sum(x[j] for x in held),K*9200)
    for i in FILES:
        count = held[i][0]
        if not count:
            continue
        mass = F(count,9200)
        numerator,denominator = held[i][j],K*count
        base += mass*(F(numerator,denominator)-MEAN)**2
        lowerL,upperL = [0]*n,[0]*n
        lowerU,upperU = [P]*n,[P]*n
        for jj in FILES:
            xx = v[jj]
            r = T*y[jj]
            for a,(small,large) in enumerate(limits[dist[i^jj]]):
                left = isqrt(P*(r+lam*small)//T)
                right = isqrt(P*(r+lam*large)//T)+1
                if xx-right>lowerL[a]:
                    lowerL[a] = xx-right
                if xx-left>upperL[a]:
                    upperL[a] = xx-left
                if xx+left<lowerU[a]:
                    lowerU[a] = xx+left
                if xx+right<upperU[a]:
                    upperU[a] = xx+right
        # All prices in the bin lie between the two midpoint limits.
        residuals = []
        scale = (2*P*denominator)**2
        charge = (scale//P)*price
        for a in range(n):
            low = lowerL[a]+lowerU[a]
            high = upperL[a]+upperU[a]
            assert 0<=low<=high<=2*P
            left = (low*denominator-2*P*numerator)**2
            right = (high*denominator-2*P*numerator)**2
            residuals.append(n*n*max(left,right)-charge*a*a)
        bill += mass*F(max(residuals),n*n*scale)
    return (base-bill)/2,D/2


def main():
    with Path(__file__).with_name("m4_witness.json").open(encoding="ascii") as f:
        obj=json.load(f)
    assert obj["scale"]==10**12 and obj["version"]==1
    seen=set()
    for data in obj["panels"]:
        for case in data["prices"]:
            key=(data["horizon"],case["target"],case["market"])
            assert key not in seen
            seen.add(key)
            gain,loss=verify(obj["scale"],data,case,512)
            print(*key,"old budget %.9f"%loss,"earnings at least %.8f"%
                  (int(gain*10**8)/1e8),flush=True)
            assert gain>0
    assert seen=={(h,t,m) for h in (1,6) for t in ("panel","outcome")
                 for m in ("agree","anchor","direct")}


if __name__=="__main__":
    main()
