"""Rigorous checks for four archived committees, independent of the search code.

Run python certify.py with the standard library. --matrices also prints J and X.
The inputs to the certificate are the binary32 parameters, not rounded scores.
"""
from ast import literal_eval
from fractions import Fraction as F
from hashlib import sha256
from math import isqrt, prod
from pathlib import Path
from struct import unpack_from
from sys import argv
from zipfile import ZipFile

ARCHIVE = Path(__file__).resolve().parent/'tables'/'offices.npz'
DIGEST = '21b98a6832b0979343732262fcd1a73525ed5fadc8a46cb8a203bed6850599c2'
ORDER = ('clear','duty','past','thin','slim','narrow','told','task','held')
CASES = [('told',(201846,)*3,-1), ('held',(201683,)*3,1), ('held',(201894,)*3,-1),
         ('task',(201778,201606,201730),-1)]
NOISE = [F(i,10) for i in (1,2,3,2,2)]
STATES = [tuple((i>>j)&1 for j in range(5)) for i in range(32)]
S = 10**25


def archive():
    assert sha256(ARCHIVE.read_bytes()).hexdigest()==DIGEST
    def values(name,dtype,shape):
        data = bag.read(name+'.npy')
        assert data[:8]==b'\x93NUMPY\x01\x00'
        start = 10+unpack_from('<H',data,8)[0]
        header = literal_eval(data[10:start].decode('ascii'))
        assert header==dict(descr=dtype,fortran_order=False,shape=shape)
        return unpack_from('<'+str(prod(shape))+{'<i8':'q','<f4':'f'}[dtype],data,start)
    with ZipFile(ARCHIVE) as bag:
        keys = values('keys','<i8',(448,))
        weights = values('g','<f4',(9,448,47))
    def load(role,key):
        i = 47*(len(keys)*ORDER.index(role)+keys.index(key))
        return list(map(F,weights[i:i+47]))
    return load


class I:
    """Closed interval with exact rational endpoints."""
    def __init__(self,l,h=None):
        self.l,self.h = F(l),F(l if h is None else h)
        assert self.l<=self.h

    def __add__(self,y):
        y = box(y)
        return I(self.l+y.l,self.h+y.h)

    __radd__ = __add__

    def __neg__(self):
        return I(-self.h,-self.l)

    def __sub__(self,y):
        return self+(-y)

    def __mul__(self,y):
        y = box(y)
        v = [x*z for x in (self.l,self.h) for z in (y.l,y.h)]
        return I(min(v),max(v))

    __rmul__ = __mul__

    def __truediv__(self,y):
        y = box(y)
        assert y.h<0 or y.l>0
        return self*I(1/y.h,1/y.l)

    def widen(self,delta):
        return I(self.l-delta,self.h+delta)

    def shown(self,n=10):
        # Display decimal enclosures, rounding outwards.
        d = 10**n
        lo,hi = self.l*d//1,-((-self.h*d)//1)
        def fmt(i):
            a,b = divmod(abs(i),d)
            return ('-' if i<0 else '')+str(a)+'.'+str(b).zfill(n)
        return '['+fmt(lo)+','+fmt(hi)+']'


def box(x):
    return x if isinstance(x,I) else I(x)


def tanh(x):
    if x<0:
        return -tanh(-x)
    # e^(2x), reduced to an argument in [0,1].
    y,k = 2*x,0
    while y>1:
        y /= 2
        k += 1
    a,b = y.numerator,y.denominator
    # Through order 24, common denominator 24! b^24.
    u=v=p=1
    for j in range(1,25):
        p *= a
        u,v = u*b*j+p,v*b*j
    # Tail bounded by twice the next term. Round away from the interval.
    lo = S*u//v
    hi = -((-S*(u*b*25+2*p*a))//(v*b*25))
    for _ in range(k):
        lo,hi = lo**2//S,-((-hi**2)//S)
    # (e^(2x)-1)/(e^(2x)+1), a monotone transform.
    return I(F(S*(lo-S)//(lo+S),S),F(-((-S*(hi-S))//(hi+S)),S))


def dot(x,y):
    return sum(i*j for i,j in zip(x,y))


def network(w):
    skip = w[:5]
    units = [w[i:i+7] for i in range(5,47,7)]
    def f(bits):
        x = [b-F(1,2) for b in bits]
        return box(dot(x,skip))+sum(tanh(dot(x,h[:5])+h[5])*h[6] for h in units)
    # l-infinity perturbations in coefficients and in inputs, respectively.
    raw = F(17,2)+F(7,2)*sum(abs(h[6]) for h in units)
    scale = sum(map(abs,skip))+sum(abs(h[6])*sum(map(abs,h[:5])) for h in units)
    return [f(x) for x in STATES],[f(post(x)) for x in STATES],raw,scale


def post(x):
    return [1-p if b else p for b,p in zip(x,NOISE)]


POSTERIOR = [[prod(1-p if i==j else p for i,j,p in zip(x,y,NOISE))
              for y in STATES] for x in STATES]
assert all(sum(row)==1 for row in POSTERIOR)


def spread(v):
    return max(u.h for u in v)-min(u.l for u in v)


def centered(x):
    m = sum(x)/32
    return [v-m for v in x]


def matrix(y,w,k):
    return [[dot(centered(z),row)/16+(k if i==j else 0)
             for j,row in enumerate(w)] for i,z in enumerate(y)]


def pair(v):
    return [v[i]-v[2] for i in (0,1)]


def plane(m):
    return [pair([a-b for a,b in zip(row,m[2])]) for row in m[:2]]


def det(m):
    return m[0][0]*m[1][1]-m[0][1]*m[1][0]


def solve(v,m):
    # v @ inv(m) in row coordinates.
    a,b = v
    return [(a*m[1][1]-b*m[1][0])/det(m),(b*m[0][0]-a*m[0][1])/det(m)]


def mixed(a,b):
    # tr(a @ adj(b)), symmetric for 2 x 2 matrices.
    return a[0][0]*b[1][1]+a[1][1]*b[0][0]-a[0][1]*b[1][0]-a[1][0]*b[0][1]


def definite(m):
    off = (m[0][1]+m[1][0])/2
    return m[0][0].l>0 and (m[0][0]*m[1][1]-off*off).l>0


def certify(bank,sense,eps):
    # All 47 parameters per network and all five reversal probabilities
    # may move independently by <= eps. Proof is for every finite k >= 0.
    k = F(1,20)  # For displaying numbers at the original price.
    assert min(NOISE)>eps and max(NOISE)+eps<1
    clean,z,w = [],[],[]
    ranges = []
    for v,u,raw,scale in bank:
        ranges.extend([spread(v)+2*raw*eps,spread(u)+2*(raw+scale)*eps])
        clean.append([a.widen(raw*eps) for a in v])
        z.append([dot(row,v).widen((raw+5*spread(v))*eps) for row in POSTERIOR])
        w.append([a.widen((raw+scale)*eps) for a in u])
    assert max(ranges)<4
    # Every distinct plan or signal pair has a role-dependent quote.
    different = []
    for panel in [clean,z,w]:
        for i in range(32):
            for j in range(i):
                gap = [v[i]-v[j] for v in panel]
                different.append(max(v.l for v in gap)-min(v.h for v in gap))
    assert len(different)==1488 and min(different)>0
    if not eps and '--matrices' in argv:
        for label,arr in [('J',matrix(z,w,k)),('X',matrix(w,w,k))]:
            print(label)
            for row in arr:
                print(' '.join(a.shown() for a in row))
    # R is independent of k.
    R = matrix([[a-b for a,b in zip(x,y)] for x,y in zip(z,w)],w,0)
    # Positive oriented derivative at both ends of each oriented edge.
    edge = [sense*(R[r][j]-R[r][i])
            for i,j in [(0,1),(1,2),(2,0)] for r in [i,j]]
    assert min(e.l for e in edge)>0
    H,G,U = plane(matrix(w,w,0)),plane(matrix(z,w,0)),plane(R)
    assert definite(H) and definite(G) and definite(plane(matrix(z,z,0)))
    Pi = solve([-x for x in pair(R[2])],U)
    Pi.append(I(1)-sum(Pi))
    assert min(v.l for v in Pi)>0
    # M(k)=I+U @ inv(H+kE). At k=0 check the sense of rotation.
    assert (sense*solve(U[0],H)[1]).l>0
    E = [[I(2),I(1)],[I(1),I(2)]]
    h0,h1,h2 = det(H),mixed(H,E),det(E)
    u0,u1,d = mixed(U,H),mixed(U,E),det(U)
    assert min(h0.l,h1.l,h2.l,d.l,(u0+d).l,u1.l)>0
    poly = (u0*u0-4*d*h0,2*u0*u1-4*d*h1,u1*u1-4*d*h2)
    assert max(r.h for r in poly)<0
    den = h0+k*h1+k*k*h2
    D = 1+(u0+k*u1+d)/den
    disc = (poly[0]+k*poly[1]+k*k*poly[2])/(den*den)
    if '--matrices' in argv:
        print('expansion numerator',(u0+d).shown(),u1.shown())
        print('discriminant numerator',*(s.shown() for s in poly))
    rho = I(F(isqrt(D.l*S*S//1),S),F(isqrt(D.h*S*S//1)+1,S))
    print('eps',eps,'max spread',I(max(ranges)).shown(5),
          'min edge',I(min(x.l for x in edge)).shown(8),
          'min quote range bound',I(min(different)).shown(7))
    print(' pi',' '.join(v.shown(7) for v in Pi),
          'modulus',rho.shown(7),'discriminant',disc.shown(7))


if __name__=='__main__':
    if not __debug__:
        raise RuntimeError('Run with assertions enabled')
    load = archive()
    for role,keys,sense in CASES:
        print('clear.duty.'+role,keys,'orientation',sense)
        bank = [network(load(name,key)) for name,key in zip(('clear','duty',role),keys)]
        for eps in [F(0),F(1,10**6)]:
            certify(bank,sense,eps)
