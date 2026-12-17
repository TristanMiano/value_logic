"""Black-box private trials with marginals of adjacent stocks."""
from collections import deque
from itertools import product
import random
import numpy as np
from school import Queries


class Site:
    def __init__(self,k):
        self.k=k
        menu=[(c,b) for c in range(1,k+1) for b in range(c)]
        self.menu=menu
        # Store the gap between two replays of the same history. If the gap
        # closes keep only the differing service decision, at most one here.
        start=tuple(b for c,b in menu)
        states=[start]
        rows=[]
        lookup={start:0}
        for q in states:
            ans=[]
            for a in (-1,1,0):
                r=[]
                for level,(c,b) in zip(q,menu):
                    if level<0 or a==0:
                        r.append(level)
                    elif a==-1:
                        r.append(level-1)
                    elif level==c-1:
                        r.append(-2)
                    else:
                        r.append(level+1)
                r=tuple(r)
                if r not in lookup:
                    lookup[r]=len(states)
                    states.append(r)
                ans.append(lookup[r])
            rows.append(ans)
        self.trans=rows
        self.go=np.array(rows,dtype=np.int32)
        self.code=np.array(states,dtype=np.int16)
        self.d=self.code==-1
        self.r=self.code==-2
        self.s=self.code>=0


class Lab:
    def __init__(self,site,role,seed,variety=0,select=None,bundles=0):
        # Map private codes to offered events. All names, event aliases and
        # the test output order are independent of simulator state.
        rng=random.Random(seed)
        alphabet=([0,1],[0,1,0,1,2],[0,1,0,2],[0,1,1,2])[variety].copy()
        rng.shuffle(alphabet)
        self.alphabet=alphabet
        self.basic=[alphabet.index(0),alphabet.index(1)]
        self.moves=[(j,) for j in alphabet]
        if bundles:
            assert variety==0
            self.moves.extend(tuple(rng.choices([0,1],k=rng.randint(2,5))) for _ in range(bundles))
            rng.shuffle(self.moves)
            self.basic=[self.moves.index((i,)) for i in range(2)]
        self.letters=len(self.moves)
        self.site=site
        self.role=role
        if select is None:
            select=list(range(len(site.menu)))
        else:
            select=list(select)
        rng.shuffle(select)
        self.select=select
        self.channel={'take':site.d,'park':site.r,'save':site.s,
                      'both':np.column_stack((site.d,site.r))}.get(role)
        if role=='both':
            select=select+[i+len(site.menu) for i in select]
            rng.shuffle(select)
        if role=='sum':
            self.channel=site.d.astype(np.int8)-site.r
        bits=self.channel[:,select]
        self.answers=[row.tobytes() for row in np.ascontiguousarray(bits)]
        def destination(s,move):
            for x in move:
                s=site.trans[s][x]
            return s
        self.go=[[destination(s,move) for move in self.moves] for s in range(len(site.trans))]
        self.hidden=np.array(self.go,np.int32)
        self.true=np.unique(np.array([tuple(x) for x in self.answers]),axis=0,return_inverse=True)[1].ravel()

    def run(self,w):
        s=0
        for letter in w:
            s=self.go[s][letter]
        return s

    def counter(self):
        return Queries(lambda w:self.answers[self.run(w)])


def check(lab,m,exhaustive=True):
    """Exact equivalence check by simultaneous reachability. No feedback to training."""
    go=np.array(m.go,dtype=np.int32)
    refs=np.array([lab.run(w) for w in m.words])
    assert len(set(refs))==len(refs)
    assert all(lab.answers[q]==m.bills[i] for i,q in enumerate(refs))
    assert all(m.run(w)==i for i,w in enumerate(m.words))
    mapped=refs[go]
    actual=lab.hidden[refs]
    edge=np.mean(mapped==actual)
    rent=np.mean(lab.true[mapped]==lab.true[actual])
    if edge==1:
        assert len(m.words)==len(lab.go)
        return edge,rent,1,-1
    if not exhaustive:
        return edge,rent,None,None
    pairs=deque([(0,0,0)])
    seen={(0,0)}
    while pairs:
        i,j,d=pairs.popleft()
        if m.bills[i]!=lab.answers[j]:
            return edge,rent,0,d
        for u,v in zip(m.go[i],lab.go[j]):
            if (u,v) not in seen:
                pairs.append((u,v,d+1))
                seen.add((u,v))
    return edge,rent,1,-1


def audit(site,lab):
    from paths import tape
    for i in range(9):
        for w in product(range(2),repeat=i):
            term=lab.run(bytes(lab.basic[x] for x in w))
            body=tuple(2*x-1 for x in w)
            reports=np.concatenate([tape(c,body) for c in range(1,site.k+1)])
            assert np.array_equal(np.column_stack([site.d[term],site.r[term],site.s[term]]),reports)
