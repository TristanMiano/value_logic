"""Price an independent return task in the primitive and Clifford languages."""
import argparse
from collections import defaultdict
from hashlib import sha256
from pathlib import Path
import re
from urllib.request import urlopen

import numpy as np
from scipy.optimize import least_squares,linear_sum_assignment
from scipy.stats import hypergeom

from ion_words import BASE,design,load_runs,scoring,short_word
from ion_quotient import PREP,PREP_B,TEST_A,TEST_B,at,join,local,readout_levels

DATA = {
    "2015_03_30-RB_0320_condensed.txt":"95ec756e5d4ead57ac6ba67b9302f11badc1dc72b956f0c4cbc585c3e47026c9",
    "2015_03_30-RB_0320_condensed_cliffs.txt":"d86a4d1907b0ef80d09b69bb9c6f3b6ff11825873924e4ee533eb49236e0448d",
    "clifford_lengths.txt":"94b2f892e41d2ab4d22181a63305bc5bb280f77a80fa287c527b5fd19e407f3f",
    "Cliffs_to_prims.py":"4cd6f3a47148cd255203b232a929197a7c5b75eaa785bf9f244b596528f172a0",
}


def data_files(directory,fetch):
    rows = []
    for name,h in DATA.items():
        path=directory/name
        if fetch and not path.exists():
            with urlopen(BASE+name,timeout=45) as source:
                blob=source.read()
            assert sha256(blob).hexdigest()==h
            path.write_bytes(blob)
        data=path.read_bytes()
        assert sha256(data).hexdigest()==h
        rows.append([l for l in data.decode("ascii").splitlines() if l and not l.startswith("#")])
    return rows


def repertoire(counts):
    used=set(design())
    _,a=local(counts,PREP,TEST_A,used)
    _,b=local(counts,PREP_B,TEST_B,used)
    rule=join(a["x"]["permutation"],b["y"]["permutation"],tuple(PREP.index(p) for p in PREP_B))
    def sig(p):
        used.update(p+s for s in TEST_A)
        return [counts[p+s][0]/counts[p+s][1] for s in TEST_A]
    base=np.array([sig(p) for p in PREP])
    shifted=np.array([sig(p+"i") for p in PREP])
    _, rule["i"]=linear_sum_assignment(np.sum((shifted[:,None,:]-base[None,:,:])**2,axis=2))
    _,rates=readout_levels(counts,PREP,rule,used)
    return rule,rates


def archive(directory,fetch):
    pr,cl,lens,code=data_files(directory,fetch)
    mapping={}
    for line in code:
        m=re.fullmatch(r"cliff_to_prims\['(Gc\d+)'\] = (\[.*\])",line)
        if m:
            mapping[m[1]]="".join(re.findall(r"'G([ixy])'",m[2]))
    assert len(mapping)==48 and len(pr)==len(cl)==len(lens)
    records=[]
    for pl,cliff,n in zip(pr,cl,lens):
        ps,k,total,*_=pl.split()
        cs,k2,total2,*_=cliff.split()
        tokens=re.findall(r"Gc\d+",cs)
        w="".join(mapping[t] for t in tokens)
        assert "".join(tokens)==cs and short_word(ps,len(w),"ixy")==w
        assert int(float(k))==int(float(k2)) and int(total)==int(total2)
        assert len(tokens)==int(n)+1
        records.append((int(n),tokens,w,int(float(k)),int(total)))
    return mapping,records


def min_good(sample_good,N,n,tail):
    lo,hi=sample_good,N
    while lo<hi:
        k=(lo+hi)//2
        if hypergeom.sf(sample_good-1,N,k,n)>tail:
            hi=k
        else:
            lo=k+1
    return lo


def main(directory,fetch):
    _,counts=load_runs(directory,fetch,max_length=12,alphabet="ixy")[-1]
    rule,rates=repertoire(counts)
    mapping,records=archive(directory,fetch)
    transformations={code:tuple(at(rule,w,j) for j in range(6)) for code,w in mapping.items()}
    print(len(records),"sequences,",len(set(mapping.values())),"primitive spellings,",
          len(set(transformations.values())),"learned transformations")
    terminal=defaultdict(int)
    identities=0
    for _,seq,w,*_ in records:
        g=np.arange(6)
        for code in seq:
            g=np.array(transformations[code])[g]
        assert g[0]==at(rule,w)
        terminal[g[0]]+=1
        identities+=int(np.all(g==np.arange(6)))
    print("endpoint counts",dict(terminal),"all-six identity words",identities,
          "archived extrema of plus rates",rates.min(),rates.max())
    ns=np.array([v[0] for v in records])
    counts=np.array([[v[4]-v[3],v[4]] for v in records])
    q=counts[:,0]/counts[:,1]
    rng=np.random.default_rng(374)
    train,test=[],[]
    for n in sorted(set(ns)):
        ids=rng.permutation(np.flatnonzero(ns==n))
        train.extend(ids[::2]); test.extend(ids[1::2])
    train,test=np.array(train),np.array(test)
    levels=np.unique(ns)
    grouped={n:counts[train[ns[train]==n]].sum(axis=0) for n in levels}
    fees=.001*sum(counts[train,1])
    # Weighted nonlinear least squares on the bin-level success proportions.
    observed=np.array([grouped[n][0]/grouped[n][1] for n in levels])
    weight=np.sqrt([grouped[n][1] for n in levels])
    def curve(x,n):
        return .5+x[0]*np.exp(-x[1]*n)
    est=least_squares(lambda x:(curve(x,levels)-observed)*weight,
                      [.49,.0004],bounds=([0,0],[.5,1])).x
    inherited=1-rates[0]
    pred={"inherited reset":np.full(len(test),inherited),
          "perfect reset":np.ones(len(test)),
          "bought pooled":np.full(len(test),sum(counts[train,0])/sum(counts[train,1])),
          "bought by length":np.array([grouped[n][0]/grouped[n][1] for n in ns[test]]),
          "bought decay":curve(est,ns[test])}
    loss={k:scoring(q[test],v)/1000 for k,v in pred.items()}
    print(len(train),len(test),"training/held-out circuits,",sum(counts[train,1]),
          sum(counts[test,1]),"shots, decay amplitude and exponent",est)
    print("regret per 1000; future uses to cover all training at .001/shot:",
          [(k,round(float(v*1000),4),int(np.ceil(fees/(loss["inherited reset"]-v)))
            if v<loss["inherited reset"] and k.startswith("bought") else None) for k,v in loss.items()])
    # Same opportunity to learn, with only a prefix of randomly ordered
    # training circuits in each length. Test data remain fixed.
    for budget in (1,2,4,8,16):
        selected=np.concatenate([train[ns[train]==n][:budget] for n in levels])
        per=np.array([counts[selected[ns[selected]==n]].sum(axis=0) for n in levels])
        f=least_squares(lambda x:(curve(x,levels)-per[:,0]/per[:,1])*np.sqrt(per[:,1]),
                        [.49,.0004],bounds=([0,0],[.5,1])).x
        gap=loss["inherited reset"]-scoring(q[test],curve(f,ns[test]))/1000
        print("decay with at most",budget,"circuits/length, reads",sum(per[:,1]),"gain/1000",
              round(float(gap*1000),5),"break-even",int(np.ceil(.001*sum(per[:,1])/gap)) if gap>0 else None)
    looks=(128,512,2048,8192)
    for n in levels:
        ids=test[ns[test]==n]
        good,total=counts[ids].sum(axis=0)
        remgood,remsize,prev=int(good),int(total),0
        successes=0
        first=None
        for planned in looks:
            take=min(planned,total)
            delta=int(take-prev)
            if delta:
                got=rng.hypergeometric(remgood,remsize-remgood,delta)
                successes+=got
                remgood-=got
                remsize-=delta
                prev=take
            lb=min_good(successes,int(total),int(take),.05/(len(levels)*len(looks)))/total
            if lb>.95 and first is None:
                first=int(take)
        print("Cliffords",n,"held-out survival",round(float(good/total),5),
              "first finite archive .95 license",first)


if __name__=="__main__":
    parser=argparse.ArgumentParser(description=__doc__)
    parser.add_argument("directory",type=Path)
    parser.add_argument("--fetch",action="store_true")
    args=parser.parse_args()
    main(args.directory,args.fetch)
