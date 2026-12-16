"""Check a whole class of two-sale proposals using exact distances.
P7-C003 · Codex (GPT-6)."""
from pathlib import Path
import sys
from fractions import Fraction as Q
from window import BASE,GOAL,STUCK,WEIGHTS,R,plus,sub,dist2
from rigidity import system,image,T,mix,ZERO
from measure import table


def run(work):
    law=system(WEIGHTS)
    v=mix(BASE,T)
    t=plus(GOAL,sub(STUCK,GOAL),R)
    pts={image(rule,v) for rule in law}
    pts.discard(None)
    pts.add(ZERO)
    def loss(x):
        pt=tuple(Q(w,x[-1]) for w in x[:-1])
        return dist2(pt,t)/sum(WEIGHTS)
    d=loss(BASE)
    e=min(loss(x) for x in pts if x!=BASE)
    assert d>0 and e>2*d
    # Check sqrt(e) > sqrt(d)+s*sqrt(b) by squaring twice.
    def ok(b):
        a=e-d-R**2*b
        return a>0 and a*a>4*d*R**2*b
    b=d-Q(8,1000000)*Q(81,4)
    u=R**2*d/(1+R**2)
    assert b>0 and ok(b) and ok(u)
    # Threshold at which the certificate is sufficient, not necessary.
    cutoff=(float(d)-((float(e)**.5-float(d)**.5)/float(R))**2)*4/81
    table(work,'isolation',[dict(points=len(pts),d2=str(d),e2=str(e),
        ratio=float(e/d),paid2=str(b),free2=str(u),sufficient=cutoff)])


if __name__=='__main__':
    run(Path(sys.argv[1]))
