"""CIFAR-10H voting trials only. No images. Reproduction writes outside the repo."""
import csv
import hashlib
from pathlib import Path
from collections import Counter
from urllib.request import urlopen
import zipfile
import numpy as np

REV="389f22d9d300ec71a4c44735d46f550c94b957ab"
DIGEST={"cifar10h-counts.npy":"9b36b4550349af56c79083356312eb4af856cc5fd3caf1f669d40b9d0bbb69ff",
        "cifar10h-raw.zip":"4b0283f9b2ae72a616eeb4a2a38474cc2a238eb041bfb8df5ead3a8a47f35aa3"}


def load(folder):
    folder=Path(folder)
    folder.mkdir(parents=True,exist_ok=True)
    for name,check in DIGEST.items():
        file=folder/name
        if not file.exists():
            with urlopen(f"https://raw.githubusercontent.com/jcpeterson/cifar-10h/{REV}/data/{name}",timeout=90) as r:
                data=r.read()
            if hashlib.sha256(data).hexdigest()!=check:
                raise ValueError(name)
            file.write_bytes(data)
        if hashlib.sha256(file.read_bytes()).hexdigest()!=check:
            raise ValueError(name)
    rows=[[] for _ in range(10000)]
    correct=np.full(10000,-1)
    checks=Counter()
    totals=Counter()
    with zipfile.ZipFile(folder/"cifar10h-raw.zip") as z:
        with z.open("cifar10h-raw.csv") as raw:
            it=csv.reader(line.decode() for line in raw)
            hdr=next(it)
            assert hdr[5:9]==["true_label","chosen_label","correct_guess","cifar10_test_test_idx"]
            for row in it:
                i=int(row[8])
                ident=int(row[0])
                if i<0:
                    assert row[2]=="1"
                    checks[ident]+=int(row[7])
                    totals[ident]+=1
                    continue
                assert row[2]=="0"
                ref=int(row[5])
                assert correct[i]==ref or correct[i]==-1
                correct[i]=ref
                rows[i].append((ident,int(row[6])))
    assert set(totals.values())=={10}
    assert min(correct)>=0
    for row in rows:
        assert len(set(t[0] for t in row))==len(row)
    def mat(threshold):
        ar=np.full((10000,max(map(len,rows))),-1,dtype=np.int16)
        for i,row in enumerate(rows):
            v=[x for j,x in row if checks[j]>=threshold]
            ar[i,:len(v)]=v
        return ar
    raw,filtered=mat(0),mat(8)
    assert np.array_equal(count(filtered),np.load(folder/"cifar10h-counts.npy",allow_pickle=False))
    ids=sorted(range(10000),key=lambda n:hashlib.sha256(f"P5-C005/crowd/{n}".encode()).digest())
    return [(m[ids],correct[ids]) for m in (raw,filtered)]


def count(x):
    return np.stack([(x==j).sum(1) for j in range(10)],axis=1)


def shuffle(x,rng,n=9):
    # First n positions of a uniform shuffle on each row.
    a=x.copy()
    k=(x>=0).sum(1)
    i=np.arange(len(x))
    for j in range(n):
        p=rng.integers(j,k)
        a[i,j],a[i,p]=a[i,p],a[i,j]
    return a[:,:n]


def moments(c,g):
    # All ordered distinct triples. Output disagreement, error, joint,
    # disagreement of both follow-ups with first.
    n=c.sum(1)
    u=c[np.arange(len(c)),g]
    q=(c*(n[:,None]-c)).sum(1)/(n*(n-1))
    e=1-u/n
    j=q-u*(n-u)/(n*(n-1))
    z=n[:,None]-c
    r=(c*z*(z-1)).sum(1)/(n*(n-1)*(n-2))
    return np.stack([q,e,j,r],axis=1)


def strata(x,g):
    c=count(x).astype(float)
    n=c.sum(1)
    w=1-moments(c,g)[:,0]
    same=np.zeros((len(x),4))
    for a in range(10):
        part=c[:,a]*(c[:,a]-1)/(n*(n-1))
        mask=part>0
        rem=c[mask].copy()
        rem[:,a]-=2
        same[mask]+=part[mask,None]*moments(rem,g[mask])
    total=moments(c,g)
    for name,y in [("overall",np.ones(len(x))),("agree",w),("dispute",1-w)]:
        v={"overall":total,"agree":same,"dispute":total-same}[name]
        yield name,y.mean(),v.sum(0)/y.sum()
