"""Infer separate, unnamed automata and select a test language by resolution alone."""
from dataclasses import dataclass
import numpy as np
from school import columns


@dataclass
class Product:
    parts: list
    letter: int
    length: int
    trials: int
    steps: int

    def __call__(self,h):
        return bytes(m(h) for m in self.parts)

    def coverage(self):
        return sum(len(m.words) for m in self.parts)

    def capacity(self):
        return [len(m.words)-2 for m in self.parts]


def fit(letters,ask,cut,design='best'):
    """Inspect the individual binary entries of an opaque bill. No simulator access."""
    size=len(ask(b''))
    alphabet=list(range(letters))
    if design=='init':
        # Myopic rival: pick the letter producing the largest number of immediate changes.
        v=ask(b'')
        score=[sum(p!=q for p,q in zip(v,ask(bytes([x])))) for x in alphabet]
        alphabet=[max(alphabet,key=lambda x:score[x])]
    if design=='once':
        alphabet=alphabet[:1]
    best=None
    for a in alphabet:
        def one(j):
            return lambda w: ask(w)[j]
        tails=[bytes([a])*n for n in range(cut+1)]
        parts=[columns(letters,tails,one(j)) for j in range(size)]
        q=Product(parts,a,cut,ask.cost,ask.length)
        if best is None or q.coverage()>best.coverage():
            best=q
    best.trials=ask.cost
    best.steps=ask.length
    return best


def rank(m,a,cut):
    """Number of repetitions until reward, infinity if absent."""
    out=[]
    for i in range(len(m.go)):
        j=i
        at=None
        for t in range(cut+1):
            if m.bills[j]:
                at=t
                break
            j=m.go[j][a]
        out.append(at)
    return out


def describe(model):
    """Put distinct states in order by time until the bill changes.
    Convert ranks to the standard language. Check the complete model for each c.
    """
    report={}
    for c,m in zip(model.capacity(),model.parts):
        r=rank(m,model.letter,model.length)
        if c<1 or set(r)!=set(range(c+1))|{None}:
            return None
        age=np.array([c+1 if x is None else x for x in r])
        if age[0] in (0,c+1):
            return None
        go=age[np.array(m.go)[np.argsort(age)]]
        if c in report and not np.array_equal(go,report[c]):
            return None
        report[c]=go
    return report


def placed(go,c,b,h,role):
    """Probe a stock never shown. A parking judge uses reflected coordinates."""
    q=b+1 if role=='take' else c-b
    for x in h:
        q=go[c][q,x]
    if q==0:
        return 'D' if role=='take' else 'R'
    if q==c+1:
        return 'R' if role=='take' else 'D'
    return 'S'


def translate(lab,model):
    """Post-training assessment. No input to the fitting procedure."""
    go=describe(model)
    site=lab.site
    if go is None:
        return 0,0,0
    cells=ok=0
    for c,b in site.menu:
        if c not in go:
            continue
        i=b+1 if lab.role=='take' else c-b
        for j,burst in enumerate(lab.moves):
            cells+=1
            u=b
            for a in burst:
                u+=2*a-1
                if not 0<=u<c:
                    break
            target=(u+1 if lab.role=='take' else c-u)
            ok+=int(go[c][i,j]==target)
    valid=cells==len(site.menu)*lab.letters and ok==cells
    if valid:
        for cap,a in go.items():
            assert np.all(a[0]==0) and np.all(a[-1]==cap+1)
    return int(valid),cells,ok
