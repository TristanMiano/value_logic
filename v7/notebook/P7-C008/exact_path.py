"""P7-C008. Exact population updates, compressing a set of last counts into bits.
All assignment and comparison calculations use integers or Fraction.
"""
from functools import lru_cache
from fractions import Fraction as F
from itertools import product
from math import comb, gcd, lcm
from pathlib import Path
import sys
from evidence import table


@lru_cache(None)
def group(m,n):
    # a,u,b. Bit v in [0,n) counts v active among the remaining clients.
    return [(a,u,b,comb(m-1,u)) for a,u,b in product(range(2), range(m), range(2))]


@lru_cache(None)
def count(n, bits):
    k = 0
    mass = moment = 0
    while bits:
        if bits & 1:
            d = comb(n-1,k)
            mass += d
            moment += k*d
        bits >>= 1
        k += 1
    return mass, moment


def sums(m,n,assigned):
    # mass, interest counts, products for pair types 11, 12, 21, 22.
    t = [0]*7
    for (a,u,b,w),bits in zip(group(m,n), assigned):
        if bits:
            x, y = count(n,bits)
            r = w*x
            s = w*y
            t[0] += r
            t[1] += b*r
            t[2] += s
            t[3] += a*b*r
            t[4] += a*s
            t[5] += u*b*r
            t[6] += u*s
    return t


def choice(n, intercept, slope, tie):
    if slope == 0:
        return tie if not intercept else ((1<<n)-1 if intercept > 0 else 0)
    if slope < 0:
        return ((1<<n)-1) ^ choice(n,-intercept,-slope, ((1<<n)-1) ^ tie)
    k,r = divmod(-intercept,slope)
    mask = (1<<n)-(1<<min(n,max(0,k+1)))
    if r == 0 and 0 <= k < n:
        mask |= tie & (1<<k)
    return mask


def initial(m,n,kind):
    mask = (1<<n)-1
    ans = []
    for a,u,b,_ in group(m,n):
        if kind == 'mix':
            val = choice(n,n*(a+u)+m*b-m*n,m,0)
        else:
            val = mask*{'job':a*b,'fact':a,'interest':b}[kind]
        ans.append(val)
    return tuple(ans)


def advance(m,n,t,activation):
    """Optimize each client target, then reassign each panel by its total gain."""
    full = 1<<(m+n)
    mult = [1,n-1,m-1,(n-1)*(m-1)]
    all_sums = [full, full//2, (n-1)*full//2]+[a*full//4 for a in mult]
    v = sums(m,n,activation)
    u = [a-b for a,b in zip(all_sums,v)]
    # Difference between the gains under choice 1 and choice 0.
    weights = [F(0)]*7
    gain = F(0)
    for k,obs in enumerate([u,v]):
        sign = 2*k-1
        for s in [-t,t]:
            for j, a in enumerate(mult):
                per_client = [1,n-1][j%2]
                den = ((1-s)*a*obs[0]/2+s*(a//per_client)*obs[1+j%2])
                joint = (1+s)*obs[3+j]/2
                prior = (1+s)/4
                val = joint/den if den else prior
                gain += (val-prior)**2 * den
                delta = (prior**2-val**2)*sign
                weights[0] += delta*a*(1-s)/2
                weights[1+j%2] += delta*s*(a//per_client)
                weights[3+j] += (val-prior)*(1+s)*sign
    common = lcm(*[w.denominator for w in weights])
    height = [int(common*w) for w in weights]
    factor = gcd(*height) or 1
    c,d,e,f,g,h,i = [x//factor for x in height]
    updated = tuple(choice(n,c+d*b+f*a*b+h*u*b,e+g*a+i*u,tie)
                    for (a,u,b,_),tie in zip(group(m,n),activation))
    return updated, gain*16/n/full


def solve(m,n,t,initial_name):
    a = initial(m,n,initial_name)
    last = F(-1)
    history = []
    t = F(str(t))
    for step in range(257):
        nxt, val = advance(m,n,t,a)
        assert val > last
        history.append(float(val))
        if nxt == a or step == 256:
            break
        last, a = val, nxt
    def agree(name):
        d = initial(m,n,name)
        num = sums(m,n,tuple(x^y for x,y in zip(a,d)))[0]
        return 1-num/(1<<(m+n))
    return dict(m=m,n=n,t=float(t),initial=initial_name,
                settled=step if nxt==a else 257, gain=float(val), first=history[0],
                job=agree('job'),fact=agree('fact'),value=agree('interest'),mix=agree('mix'))


def run(out):
    rows = []
    for m,n in [(k,k) for k in [8,16,32,48,64,80,96,128,192,256]]+[(32,256),(256,32)]:
        for t in [0.,.4,.6,1.]:
            for name in ['job','fact','interest','mix']:
                rows.append(solve(m,n,t,name))
        print(m,n,len(rows),flush=True)
    table(out,'population_exact',rows)


if __name__ == '__main__':
    run(Path(sys.argv[1]))
