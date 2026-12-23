"""P7-C013 · First ring panel. Codex (GPT-6).
All information for choosing responses flows through play() and appoint().
"""
import csv
import sys
from pathlib import Path
import numpy as np
from scipy.stats import beta, t
from channel import games, level, reader

N=11
RULES=games()
WHIRL, FLAT=RULES[0], level()
KINDS={"W":WHIRL, "F":FLAT}
TESTS=("broad F-W","own W-F","F-local","raw-F","dict recovery",
       "intact F-W","joint","net buy")
MARGINS=(.055,.005,.025,.015,.70,.001,.65,.012)
A=.05/len(TESTS)

def error_band(v,alpha=A):
    y=np.asarray(v)
    h=t.isf(alpha/2,len(y)-1)*y.std(ddof=1)/np.sqrt(len(y))
    return y.mean()-h, y.mean()+h

def exact(v,alpha=A):
    k=int(np.sum(v))
    n=len(v)
    return (0 if not k else beta.ppf(alpha/2,k,n-k+1),
            1 if n==k else beta.isf(alpha/2,k+1,n-k))

def summarize(rows,path):
    lines=[]
    for j,(name,margin) in enumerate(zip(TESTS,MARGINS)):
        v=[r[name] for r in rows]
        l,h=(exact if name=="joint" else error_band)(v)
        ok=(l>-margin and h<margin) if name=="intact F-W" else l>margin
        lines.append((name,np.mean(v),l,h,margin,int(ok)))
    dump(path/"tests.csv",["contrast","estimate","lower","upper","margin","clears"],lines)
    means=[]
    for name in rows[0]:
        if name in TESTS: continue
        v=[r[name] for r in rows]
        means.append((name,np.mean(v),*error_band(v,.05)))
    dump(path/"means.csv",["outcome","mean","lower_marginal","upper_marginal"],means)

def dump(path,names,rows):
    with path.open("w",newline="",encoding="utf-8") as f:
        w=csv.writer(f,lineterminator="\n")
        w.writerow(names)
        for row in rows:
            w.writerow([f"{v:.9f}" if isinstance(v,(float,np.floating)) else v for v in row])

def contests(rng,n):
    p=rng.dirichlet(np.ones(N),size=n)
    archive=rng.multinomial(128,p)/128
    local=rng.multinomial(12,p)/12
    return p, archive, local

def learn(y,hist):
    # Historical counts contain no labels about the private payoff convention.
    z=y-y.mean(axis=1,keepdims=True)
    ridge=np.linalg.solve(z.T@z+.02*np.eye(N),z.T@(hist-1/N))
    predicted=hist@RULES.transpose(0,2,1)
    fit=((predicted-y)**2).sum(axis=(1,2)).argmin()
    return ridge, RULES[fit]

def first_max(x):
    # Detach numerical ties on the intact path.
    return np.round(x,12).argmax(axis=1)

def play(archive,local,tables,maps,goals,noise):
    reports={"raw":archive,"local":local}
    moves={}
    for k,T in tables.items():
        scores=archive@T.T
        y=scores+noise[k]
        z=y-y.mean(axis=1,keepdims=True)
        ridge,typed=maps[k]
        reports[k]=z@ridge
        reports[k+"d"]=z@reader(typed)
        reports[k+"k"]=z@reader(T)
        reports[k+"i"]=scores@reader(T,noise=0.)
        moves[k+"h"]=first_max(scores)
    for k,pred in reports.items():
        moves[k]=first_max(np.einsum("sij,sj->si",goals,pred))
    return moves,reports

def grade(moves,p,goals):
    value=np.einsum("sij,sj->si",goals,p)
    i=np.arange(len(p))
    return {k:value[i,move].mean() for k,move in moves.items()} | {"ceiling":value.max(axis=1).mean()}

def appoint(practice,kinds):
    # The local estimate always wins exact ties.
    fees={"local":0.,**{k:(.01 if k.endswith("h") else .02) for k in kinds}}
    best=max(fees,key=lambda k:practice[k]-fees[k])
    return best,fees[best]

def trial(seed):
    rng=np.random.default_rng(seed)
    tables={k:T*rng.choice([-1,1]) for k,T in KINDS.items()}
    test=contests(rng,512)
    p,archive,local=test
    future=RULES[rng.integers(len(RULES),size=len(p))]
    results={}
    joint=True
    for side in (1,-1):
        # Same deployment, independent training, comparison, and transmission noise.
        q,x,_=contests(rng,192)
        hist=rng.multinomial(128,q)/128
        maps={k:learn(x@T.T+rng.normal(0,.15,x.shape),hist) for k,T in tables.items()}
        q,a,b=contests(rng,384)
        goals=side*RULES[rng.integers(len(RULES),size=len(q))]
        noise={k:rng.normal(0,.15,a.shape) for k in tables}
        practice,_=play(a,b,tables,maps,goals,noise)
        practice=grade(practice,rng.multinomial(64,q)/64,goals)
        buy,fee=appoint(practice,["F"])
        hire,_=appoint(practice,["Fh"])
        full,cost=appoint(practice,["Fh","Wh","F","W"])
        noise={k:rng.normal(0,.15,archive.shape) for k in tables}
        moves,reports=play(archive,local,tables,maps,side*future,noise)
        s=grade(moves,p,side*future)
        joint &= (buy=="F" and hire=="local")
        if side==1:
            conventional=np.broadcast_to(WHIRL,(len(p),N,N))
            nmoves,_=play(archive,local,tables,maps,conventional,noise)
            narrow=grade(nmoves,p,conventional)
            results.update({"narrow_"+k:v for k,v in narrow.items()})
            results["own W-F"]=narrow["W"]-narrow["F"]
        for k in tables:
            s[k+"_ident"]=np.array_equal(maps[k][1],tables[k])
            for m in ("","k","d","i"):
                s[k+m+"_recover"]=1-np.mean(((reports[k+m]-(p-1/N))**2).sum(axis=1))*132/10
        s.update({"pay_F":buy=="F","hire_F":hire=="Fh","loss_buy":s[buy]-fee<s["local"],
                  "full_F":full=="F","full_W":full=="W","full_hire":full.endswith("h"),
                  "full_gain":s[full]-cost-s["local"],"broad F-W":s["F"]-s["W"],
                  "F-local":s["F"]-s["local"],"raw-F":s["raw"]-s["F"],
                  "dict recovery":s["Fd_recover"],"intact F-W":s["Fi"]-s["Wi"],
                  "net buy":s[buy]-fee-s["local"]})
        for k,v in s.items():
            results[k]=results.get(k,0.)+float(v)/2
    results["joint"]=int(joint)
    return results

if __name__=="__main__":
    dest=Path(sys.argv[1])
    dest.mkdir(parents=True,exist_ok=True)
    rows=[trial(13013000+i) for i in range(384)]
    assert len(rows)==384
    summarize(rows,dest)
    dump(dest/"histories.csv",["seed"]+list(TESTS),
         [[13013000+i]+[r[name] for name in TESTS] for i,r in enumerate(rows)])
    print((dest/"tests.csv").read_text())
