"""Test a complete pair of operations at all gains. One fit is one unit."""
import argparse, hashlib, csv
from multiprocessing import Pool
from pathlib import Path
from line_proof import Network, np, constant, dyadic, cat
from crossover import NAMES, fit
from reports import axes

TEST=("buy_edge","buy_plain","buy_center","direct_center","buy_cal","add")
FIELDS=np.array([[0,0],[1,0],[0,1],[1,1]],int)
def query_data(seed,direct,r):
    rotation=axes(seed)
    base=np.log(np.where(FIELDS,1.,1./r))@rotation
    gain=np.ones(2)@rotation
    pair=(np.array([1.,.03]),np.array([r,.03]))
    if direct:
        pair=(np.array([r**.5,.03]),np.array([r**1.5,.03]))
    # Read an individual input with the earlier questions for r=9.
    # Same marginal question for both codes, adjusted for single-report range.
    check=np.array([.9,.08])*(3. if direct else 1.)
    tests=np.array([[np.stack([np.log(v[::s])@rotation,gain]) for s in (1,-1)]
                    for v in (check,*pair)])
    return base,tests

def digest(items):
    return hashlib.sha256(b''.join(np.asarray(a,dtype='<f8').tobytes() for a in items)).hexdigest()

def battery(seed,tag,weights,small=False):
    direct=tag.startswith("direct")
    add=tag=="add"
    r=3**(4/3) if small else 9.
    base,tests=query_data(seed,direct,r)
    net=Network(weights)
    total=0
    h=[constant(v) for v in base]
    if not add:
        h=[net.fixed(x,0) for x in h]
    queries=[[dyadic(z) for z in row] for row in tests]
    results=[[],[],[]]
    def check(g,i,x,bit):
        nonlocal total
        z,n=net.verify(x,queries[g][i],bool(bit),add)
        results[g].append(z)
        total+=n
    for a,x in enumerate(h):
        for i in (0,1):
            check(0,i,x,FIELDS[a,i])
        for b,y in enumerate(h):
            pair=cat(x,y,add)
            if not add:
                pair=net.fixed(pair,4)
            for i in (0,1):
                u,v=FIELDS[a,i],FIELDS[b,i]
                check(1,i,pair,u&v)
                check(2,i,pair,(u|v) if direct else (u^v))
    m=[min(rr) for rr in results]
    return dict(seed=seed,arm=tag,code='middle' if small else 'nine',
                input_margin=float(m[0]),and_margin=float(m[1]),second_margin=float(m[2]),
                operations=int(min(m[1:])>0),all_checks=int(min(m)>0),
                pieces=total,sha256=digest([base,tests,*weights]))

def run(seed):
    results=[]
    nets=fit(seed,width=4)
    for tag,w in zip(NAMES,nets):
        if tag not in TEST:
            continue
        results.append(battery(seed,tag,w))
        if tag=="buy_edge":
            results.append(battery(seed,tag,w,True))
    print(seed,flush=True)
    return results,nets[NAMES.index("buy_edge")]

def save(path,seed,w):
    base,tests=query_data(seed,False,9.)
    with path.open("xb") as f:
        np.savez_compressed(f,seed=seed,base=base,tests=tests,**{"w"+str(i):v for i,v in enumerate(w)})

if __name__=="__main__":
    p=argparse.ArgumentParser()
    p.add_argument("prefix",type=Path)
    p.add_argument("--start",type=int,default=196401)
    p.add_argument("--n",type=int,default=64)
    p.add_argument("--workers",type=int,default=6)
    args=p.parse_args()
    seen=set()
    with args.prefix.with_suffix(".csv").open("x",newline="") as f,Pool(args.workers) as pool:
        writer=None
        for rows,w in pool.imap(run,range(args.start,args.start+args.n)):
            row=rows[0]
            assert row["arm"]=="buy_edge" and row["code"]=="nine"
            if writer is None:
                writer=csv.DictWriter(f,fieldnames=row.keys(),lineterminator="\n")
                writer.writeheader()
            writer.writerows(rows)
            f.flush()
            flag=row["all_checks"]
            if flag not in seen:
                save(args.prefix.with_suffix("."+str(flag)+".npz"),row["seed"],w)
                seen.add(flag)
