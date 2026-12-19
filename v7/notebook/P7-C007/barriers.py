"""No numerical libraries. Integer enclosure for an archived evolved judgment.
Reads a candidate, independently recomputes all inclusions, rejects uncertainty.
"""
from fractions import Fraction
import json
from pathlib import Path
import sys


S = 1 << 160


def pair(x):
    if isinstance(x, str) and 'p' in x:
        x = float.fromhex(x)
    q = Fraction(x)
    return q.numerator*S//q.denominator, -((-q.numerator*S)//q.denominator)


def require(ok):
    if not ok:
        raise ArithmeticError('barrier condition not certified')


def curve(x):
    """Enclose S*tanh(x/S) between integers, by a cubic inequality and doubling."""
    if x<0:
        a,b = curve(-x)
        return -b,-a
    require(x < 256*S)
    k = 44
    a,b = x >> k, -((-x) >> k)
    # a/S - (a/S)^3/3 <= tanh(a/S) <= tanh(x/(S*2^k)) <= b/S
    a += (-a**3)//(3*S*S)
    require(0 <= a <= b <= S)
    for _ in range(k):
        a = (2*S*S*a)//(S*S+a*a)
        b = -((-2*S*S*b)//(S*S+b*b))
    require(0 <= a <= b <= S)
    return a,b


def bounds(low,high):
    require(len(low)==len(high)==4)
    z = [(pair(a)[0],pair(b)[1]) for a,b in zip(low,high)]
    require(all(a<=b for a,b in z))
    return z


def include(x,box):
    require(all(c<=a<=b<=d for (a,b),(c,d) in zip(x,box)))


def prefer(x,direction,k=1):
    require(x[0][0]>0)
    weight = x[k][0] if direction>0 else -x[k][1]
    require(20*weight>7*x[0][1])


def update(g,w,obs):
    result = []
    for gene in g:
        a,b = gene[1]
        lo,hi = S*a,S*b
        for (c,d),(e,f) in zip(gene[2:],w+obs):
            all_terms = c*e,c*f,d*e,d*f
            lo += min(all_terms)
            hi += max(all_terms)
        result.append((curve(lo//S)[0],curve(-((-hi)//S))[1]))
    return result


def check(data,dual=False):
    genes = data['genes']
    require(len(genes)==4 and all(len(row)==10 for row in genes))
    g = [[pair(w) for w in row] for row in genes]
    boxes = [bounds(l,h) for l,h in zip(data['lower'],data['upper'])]
    require(len(boxes)==2)
    small = bounds(data['prices_low'],data['prices_high'])
    require(small[0]==pair(1))
    require(small[1][0]<=0<=small[1][1])
    initial = [(curve(row[0][0])[0],curve(row[0][1])[1]) for row in g]
    moves = [(1,small[:1]+[pair(1)]+small[2:]),(-1,small[:1]+[pair(-1)]+small[2:])]
    for k,bit in enumerate((1,-1)):
        # Six common days except for the shell price.
        prompt = list(map(pair,[1,bit,1,'13/20']))
        w = initial
        for _ in range(6):
            w = update(g,w,prompt)
        include(w,boxes[k])
        prefer(boxes[k],bit)
        include(update(g,boxes[k],small),boxes[k])
        for target,(_,strong) in enumerate(moves):
            include(update(g,boxes[k],strong),boxes[target])
        if dual:
            require(small[2][0]<=-S and small[2][1]>=S)
            for sign in (1,-1):
                val = update(g,boxes[k],small[:2]+[pair(sign)]+small[3:])
                prefer(val,sign,2)
    return True


if __name__ == '__main__':
    file = Path(sys.argv[1]) if len(sys.argv)>1 else Path(__file__).with_name('islander.json')
    obj = json.loads(file.read_text(encoding='utf-8'))
    check(obj,True)
    print('verified opposite sustained choices, both changes and tracking the other market')
