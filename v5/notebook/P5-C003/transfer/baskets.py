"""Two new MDPs whose terminal rewards come from anonymous preference data.

Research access only. No respondent records written to the checkout.
See ../buyers_plan.md for domain details and acknowledgments.
"""
from functools import cache
from hashlib import sha256
from io import BytesIO
from pathlib import Path
from zipfile import ZipFile
import argparse
import urllib.request
import numpy as np
from solve import Game, argbest

SOURCES=("sushi","humor")
PROBLEMS=("offer","veto")
FILES=(("https://www.kamishima.net/asset/sushi3-2016.zip",
        "4f8bbf3acd6f796cb3d0add6c73c394664982c57d3b48e75e92014e5278558a8"),
       ("https://goldberg.berkeley.edu/jester-data/jester-data-1.zip",
        "cb7841756ded125b15f3d95c9f8241224065e96354c132a46ae4214deeab7615"))
POOL=64
JUDGES=24
LATER=96
GROUPS=32
SEED=812330


@cache
def customers(folder,source,download=False):
    url,digest=FILES[source]
    path=Path(folder)/url.split("/")[-1]
    if download and not path.exists():
        path.parent.mkdir(exist_ok=True,parents=True)
        content=urllib.request.urlopen(url,timeout=60).read()
        assert sha256(content).hexdigest()==digest
        path.write_bytes(content)
    data=path.read_bytes()
    assert sha256(data).hexdigest()==digest
    with ZipFile(BytesIO(data)) as z:
        if source==0:
            raw=np.loadtxt(BytesIO(z.read("sushi3-2016/sushi3a.5000.10.order")),
                           dtype=int,skiprows=1)
            assert raw.shape==(5000,12)
            order=raw[:,2:]
            assert np.all(np.sort(order,axis=1)==np.arange(10))
            # First listed item is most preferred (README-en.txt).
            value=1-np.argsort(order,axis=1)/9
        else:
            from python_calamine import CalamineWorkbook
            book=CalamineWorkbook.from_filelike(BytesIO(z.read("jester-data-1.xls")))
            table=np.array(book.get_sheet_by_index(0).to_python(),dtype=float)
            assert table.shape==(24983,101)
            ref=table[:,[5,7,8,13,15,16,17,18,19,20]]
            ok=(ref!=99).all(1)&(np.ptp(ref,axis=1)>0)
            value=(ref[ok]+10)/20
    assert np.min(value)>=0 and np.max(value)<=1
    assert len(value)>=POOL+(JUDGES+LATER)*GROUPS
    return np.random.default_rng([SEED,source]).permutation(value)


def cohort(folder,source,b):
    x=customers(folder,source)
    a=POOL+b*(JUDGES+LATER)
    return x[:POOL],x[a:a+JUDGES],x[a+JUDGES:a+JUDGES+LATER]


def payment(folder,source,b,game):
    teacher,judges,same=cohort(folder,source,b)
    other=cohort(folder,1-source,b)[2]
    # Unknown pairing between domains, independently permuted for each new user.
    rng=np.random.default_rng([SEED+1,source,b])
    shifted=rng.permuted(other,axis=1)
    order=[mask.bit_length()-1 for mask,_ in game.end]
    assert len(order)==10 and sorted(order)==list(range(10))
    def final(x):
        return x[:,order].T
    return final(teacher),final(judges),final(np.vstack([same,shifted]))


@cache
def members(mask):
    return tuple(j for j in range(10) if mask>>j&1)


class Basket:
    duel=False

    def __init__(self,name,hazard):
        assert name in PROBLEMS and 0<hazard<1
        self.offer=name=="offer"
        self.h=hazard
        self.actions=2 if self.offer else 10
        self.start=[(1023,j) for j in range(10)] if self.offer else [(1023,-1)]

    def step(self,s):
        return 10-s[0].bit_count()

    def side(self,s):
        return 1

    def orbit(self,s):
        # Keep all offers from the same inventory together.
        return s[0]

    def attributes(self,s):
        return tuple((s[0]>>j)&1 for j in range(10))

    def raw(self,s):
        if self.offer:
            return self.attributes(s)+tuple(int(s[1]==j) for j in range(10))
        return self.attributes(s)

    def structural(self,s):
        return (s[0].bit_count(),)

    def outcome(self,s):
        # There is no normative winner. This placeholder is not a teaching goal.
        return 0.

    def finished(self,s):
        return s[0].bit_count()==1

    def moves(self,s):
        mask,now=s
        if self.offer:
            yield 0,(((1<<now,-1),1.),)
            actions=[(1,now)]
        else:
            actions=[(j,j) for j in members(mask)]
        for action,j in actions:
            rest=mask^(1<<j)
            if self.finished((rest,-1)):
                yield action,(((rest,-1),1.),)
                continue
            options=[]
            for x in members(rest):
                options.append(((1<<x,-1),self.h/len(members(rest))))
                # Offer: inspect the next item. Veto: another participant
                # then deletes a uniformly random item before we move again.
                nxt=(rest,x) if self.offer else (rest^(1<<x),-1)
                options.append((nxt,(1-self.h)/len(members(rest))))
            yield action,tuple(options)


@cache
def market(name,rate):
    return Game(name,Basket(name,rate))


def verify(g):
    """No compressed tables: explicit recurrence for payoffs at each item."""
    h=g.spec.h
    rng=np.random.default_rng(130148)
    x=rng.random(size=(10,4))
    @cache
    def solve(mask):
        js=members(mask)
        if len(js)==1:
            return x[js[0]]
        if g.spec.offer:
            ans=[]
            for j in js:
                rest=mask^(1<<j)
                wait=h*x[list(members(rest))].mean(0)+(1-h)*solve(rest)
                ans.append(np.maximum(x[j],wait))
            return np.mean(ans,axis=0)
        # With monotone preferences, removing the worst remaining item
        # maximizes all continuation values. Verify this independently.
        resp=[]
        for col in range(x.shape[1]):
            remove=min(js,key=lambda j:x[j,col])
            rest=mask^(1<<remove)
            resp.append(np.mean([h*x[j,col]+(1-h)*
                (solve(rest^(1<<j))[col] if len(js)>2 else x[j,col])
                for j in members(rest)]))
        return np.array(resp)
    pay=x[[s[0].bit_length()-1 for s in g.end]]
    q,v=g.solve(pay)
    for mask in {s[0] for s in g.states}:
        group=[g.index[(mask,k)] for k in (members(mask) if g.spec.offer else (-1,))]
        assert np.max(abs(v[group].mean(0)-solve(mask)))<1.e-11
    assert np.max(abs(g.evaluate(pay,argbest(q,g.offset),np.array(g.initial))-solve(1023)))<1.e-11
    tr=[len(g.parts(500+i)[0]) for i in range(GROUPS)]
    print(g.name,h,g.n,g.e,g.L,min(tr))
    return g


if __name__=="__main__":
    p=argparse.ArgumentParser()
    p.add_argument("data",type=Path)
    p.add_argument("--download",action="store_true")
    args=p.parse_args()
    for i in range(2):
        print(SOURCES[i],customers(args.data,i,args.download).shape)
    for name in PROBLEMS:
        a=verify(market(name,.25))
        b=verify(market(name,.75))
        assert a.states==b.states and a.end==b.end
